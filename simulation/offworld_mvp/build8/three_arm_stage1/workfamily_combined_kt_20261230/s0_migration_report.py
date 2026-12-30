"""Read saved all-body economic histories; verify exact population and money identities."""
from s0_audit_growth import H,cfg,load,show
import physical_place as pp
import habitat as hb
import capital
from decimal import ROUND_DOWN
hb.FACTORS=load(H,"habitat_factors.json")
pp.QUOTES=load(H,"propulsion_quotes.json")
from collections import Counter,defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from pathlib import Path
import csv,json,hashlib,gzip,sys,subprocess,io,shutil
settings=load(H,'migration_settings.json')
assert hashlib.sha256((H/'migration_settings.json').read_bytes()).hexdigest()==cfg['migration']['sha256']
def write(name,rows,fields=None):
    with (H/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def exact(x):return show(F(x))
def jobs(r):return sum((F(r[k]) for k in ('site_jobs','inherited_service_jobs','local_jobs')),F())
def exact_gate(name,reference="G3"):
    d=H/'runs'/name
    if True:
        assert name=='A0' and reference=='G3'
        # Compare committed public outputs, not mutable working-tree baselines.
        root=H.parents[4]
        prefix=H.parent/'engine_kt_20261229'/'runs'/reference
        commit='c9c747e71bdca13bfc2d0e265f2c54950001cec3'
        def old(f):
            rel=str((prefix/f).relative_to(root))
            for suffix in ('','.gz'):
                proc=subprocess.run(['git','-C',str(root),'show',commit+':'+rel+suffix],capture_output=True)
                if proc.returncode==0:return gzip.decompress(proc.stdout) if suffix else proc.stdout
            raise FileNotFoundError(f)
        def new(f):
            p=d/f
            return p.read_bytes() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes())
        evidence={}
        files=('ordered_kernel_digest.json inventory.json inventory.csv cash_blocks.json site_lifecycle.json owner_funding.json owner_decisions.json expansion_decisions.json selection_decisions.json deposit_events.json deposits_yearly.csv owner_body_conservation.csv owner_yearly.csv local_body_year.csv local_need_year.csv local_capacity_projects.json earmark_receipts.json pooled_spending.json sponsor_limit_blocks.json cumulative_by_year.csv checks.json changes.json additions.json choices.json annual.json maintenance.json price_rows.json market_yearly.csv market_offers.json migration_body_year.csv market_cash_audit.csv earth_account_yearly.csv frontier_sponsor_year.csv frontier_nodes.json frontier_depots.json frontier_discounts.json start_references.json deposit_identity.csv state_transitions.csv institutional_body_year.csv institutional_payments.csv sponsor_budget_year.csv').split()
        for f in files:evidence[f]=old(f)==new(f)
        for f in ('yearly.csv','local_yearly.csv','progress_yearly.csv','growth_yearly.csv','market_reconciled.csv'):
            def norm(data):
                return [[(k,v) for k,v in r.items() if k not in ('run','current_rss_kib','peak_rss_kib','seconds_this_year','elapsed_seconds')] for r in csv.DictReader(io.StringIO(data.decode()))]
            evidence[f]=norm(old(f))==norm(new(f))
        f=next(d.glob('*_report.json*')).name.removesuffix('.gz')
        a=json.loads(old(f));b=json.loads(new(f))
        for v in (a,b):v.pop('runtime_seconds',None)
        evidence['full_report']=a==b
        for f in ('local_summary.json','growth_checks.json','market_checks.json','ceres_equivalence.json'):
            a=json.loads(old(f));b=json.loads(new(f))
            # Runtime telemetry and the label of the run are not economic outputs.
            def clean(v):
                if isinstance(v,dict):
                    return {k:clean(x) for k,x in v.items() if k not in ('peak_rss_kib','current_rss_kib','run','name','runtimes')}
                if isinstance(v,list):return [clean(x) for x in v]
                return v
            evidence[f]=clean(a)==clean(b)
    (d/('bundle_exact_gate_'+reference+'.json')).write_text(json.dumps(evidence,indent=2)+'\n')
    assert all(evidence.values()),[k for k,v in evidence.items() if not v]
    print('EXACT_GATE',name,reference,len(evidence),'PASS',flush=True)
if len(sys.argv)>1 and sys.argv[1]=='--gate':
    exact_gate(sys.argv[2]);sys.exit(0)
bundle=load(H,'bundle_settings.json')
assert hashlib.sha256((H/'bundle_settings.json').read_bytes()).hexdigest()==cfg['bundle']['sha256']
engine=load(H,'engine_settings.json')
assert hashlib.sha256((H/'engine_settings.json').read_bytes()).hexdigest()==cfg['engine']['sha256']
annual=[];detail=[];summary=[];checks={};all_arrivals=[];strict_failures=[];sponsor_year=[];sponsor_summary=[];payments=[]
assert load(H/'runs','hidden_field_test.json')['deliberate_hidden_field']=='REJECTED'
demo=load(H,'settings.json');q=D(1).scaleb(-demo['flow_decimal_places']);leaving=F(demo['values']['leaving_share']);wage=F(engine['wage_per_job'])
def quant(x):
    with localcontext() as ctx:
        ctx.prec=80
        return F((D(x.numerator)/D(x.denominator)).quantize(q))
def optional(d,f):
    return load(d,f) if (d/f).exists() or Path(str(d/f)+'.gz').exists() else []
def combine():
    names=list(bundle['grid']);all_names=[x['name'] for x in cfg['step6']['runs']]
    yearly=[];summary=[];sponsors=[];strict=[];controls={};byrun={};final={};body_detail=[];top=[]
    for n in all_names:
        d=H/'runs'/n
        assert load(d,'COMPACT_DONE.json')['audited']
        controls[n]=load(d,'bundle_checks.json')
        strict.extend(load(d,'bundle_strict_money_failures.csv'))
        if n in names:
            y=load(d,'bundle_yearly.csv');yearly.extend(y);byrun[n]={int(r['year']):r for r in y}
            summary.extend(load(d,'bundle_summary.csv'));sponsors.extend(load(d,'bundle_sponsor_summary.csv'))
            with gzip.open(d/'bundle_ledger.csv.gz','rt') as f:
                final[n]={r['body']:F(r['residents']) for r in csv.DictReader(f) if int(r['year'])==cfg['clock']['end_year']}
            top.extend(dict(run=n,rank=i+1,body=b,residents=exact(v)) for i,(b,v) in enumerate(sorted(final[n].items(),key=lambda x:(-x[1],x[0]))[:5]))
    selection=set(bundle['report_bodies'])|{r['body'] for r in top}
    # One complete, lossless body-year CSV compressed in place; no giant uncompressed staging copy.
    count=0;jobtot=defaultdict(F)
    with gzip.GzipFile(str(H/'attribution_ledger.csv.gz'),'wb',mtime=0) as gz:
        with io.TextIOWrapper(gz,encoding='utf-8',newline='') as out:
            writer=None
            for n in all_names:
                d=H/'runs'/n
                with gzip.open(d/'bundle_ledger.csv.gz','rt') as src:
                    for r in csv.DictReader(src):
                        if writer is None:
                            writer=csv.DictWriter(out,fieldnames=list(r));writer.writeheader()
                        writer.writerow(r);count+=1
                        for k in ('site_jobs','service_jobs','local_jobs','institutional_jobs'):jobtot[n,int(r['year']),k]+=F(r[k])
                        if n in names and r['body'] in selection:body_detail.append(r)
    assert count==sum(x['population_body_years'] for x in controls.values())
    # Verify complete combined row count before removing the redundant per-run copies.
    with gzip.open(H/'attribution_ledger.csv.gz','rt') as f:assert sum(1 for _ in csv.DictReader(f))==count
    # Retain compact per-run sources locally for a resumable report build; release only the combined ledger.
    attrib=[];cumulative=defaultdict(F)
    fields=('founders','arrivals','births','deaths','departures','arrivals_mine','arrivals_service','arrivals_local','arrivals_institutional')
    for y in sorted(byrun[names[0]]):
        r={n:F(byrun[n][y]['residents']) for n in names}
        gains={k:r[n]-r['A0'] for k,n in zip(('H','D','M'),('A1','A2','A3'))}
        losses={k:r['A4']-r[n] for k,n in zip(('H','D','M'),('A5','A6','A7'))}
        row=dict(year=y,**{n:exact(v) for n,v in r.items()},**{'gain_'+k:exact(v) for k,v in gains.items()},**{'loss_'+k:exact(v) for k,v in losses.items()},interaction=exact(r['A4']-r['A0']-sum(gains.values(),F())))
        for n in ('A0','A4'):
            for field in fields:
                v=F(byrun[n][y][field]);cumulative[n,field]+=v
                row[n+'_'+field]=exact(v);row[n+'_cumulative_'+field]=exact(cumulative[n,field])
            for k in ('site_jobs','service_jobs','local_jobs','institutional_jobs'):row[n+'_'+k]=exact(jobtot[n,y,k])
        attrib.append(row)
    write('growth_attribution_yearly.csv',attrib);write('growth_yearly.csv',yearly);write('growth_summary.csv',summary);write('sponsor_summary.csv',sponsors);write('largest_bodies.csv',top);write('selected_bodies_yearly.csv',body_detail)
    write('empty_bodies.csv',[dict(run=n,body=b,residents=exact(v),status='ZERO' if v==0 else 'FRACTIONAL_BELOW_ONE') for n in names for b,v in sorted(final[n].items()) if v<1])
    write('strict_money_failures.csv',strict,['run','year','residual','disposition'])
    (H/'bundle_checks.json').write_text(json.dumps(controls,indent=2)+'\n')
    finalrow=attrib[-1];strongest=max(('H','D','M'),key=lambda k:F(finalrow['gain_'+k]))
    lines=['# Growth bundle + attribution — EXPERIMENTAL NONCANON','','All 90 bodies, 20 sponsors, 2026–2226. G3 baseline, WD/J/X on. H/D/M authored values PLACEHOLDER. Existing housing and cash limits remain. See bundle_settings.json. Attribution is computed after the run, with workers allocated proportionately across job types and the actual arrivals split by largest remainder at the inherited population quantum. It does not change results. Empty = fewer than one expected resident.','', '|Run|2050|2100|2150|2200|2226|Bodies 2226|Arrivals|Departures|Housing-limited body-years|Housing spending|Funded job-years|Unfunded job-years|Sponsors short|Mine starts|Cash-blocked site-years|Max price ratio|','|'+'|'.join(['---']+['---:']*15)+'|']
    keys=['run',*['residents_'+str(y) for y in bundle['report_years']],'bodies_2226','arrivals','departures','housing_limited_body_years','housing_spending','institutional_job_years','unfunded_job_years','sponsors_unable_to_pay','mine_starts','cash_blocked_site_years','max_price_ratio']
    for r in summary:lines.append('|'+'|'.join(r[k] if k=='run' else format(D(r[k]),'.3f') for k in keys)+'|')
    lines+=['','2226 single-switch growth gains: '+', '.join(k+' '+finalrow['gain_'+k] for k in ('H','D','M'))+'. Removal losses: '+', '.join(k+' '+finalrow['loss_'+k] for k in ('H','D','M'))+'. Interaction: '+finalrow['interaction']+'.','',strongest+' had the largest single-switch contribution to final population; the all-on interaction and leave-one-out effects are shown separately.','Remaining limits are the existing local housing room and available sponsor/body cash, quantified in yearly and summary CSVs.','','A0 exact G3 reproduction; ten Ceres ordered equivalence runs; exact body, global, sponsor and population checks except inherited S0 global residuals. See bundle_checks.json and strict_money_failures.csv. All completed transient output hashes are in per-run audited_raw_manifest.csv; detailed requested data and cash evidence retained.','', 'Data: growth_attribution_yearly.csv, growth_yearly.csv, growth_summary.csv, attribution_ledger.csv.gz, selected_bodies_yearly.csv, largest_bodies.csv, empty_bodies.csv, sponsor_summary.csv.']
    (H/'REPORT.md').write_text('\n'.join(lines)+'\n')
    print('COMBINED',count,finalrow,flush=True)
if len(sys.argv)>1 and sys.argv[1]=='--combine':combine();sys.exit(0)
assert sys.argv[1]=='--one'
for spec in cfg['step6']['runs']:
    name=spec['name']
    if name!=sys.argv[2]:continue
    d=H/'runs'/name;ident=load(d,'input_identity.json')
    assert ident['bundle']['sha256']==cfg['bundle']['sha256'] and ident['bundle_inputs']==bundle
    assert ident['engine']['sha256']==cfg['engine']['sha256'] and ident['engine_inputs']==engine
    assert ident['migration']['sha256']==cfg['migration']['sha256'] and ident['migration_inputs']==settings
    assert not spec['frontier_S']
    inv=load(d,'inventory.json');assert len(inv['body_catalog'])==90
    entries=load(d,'demand_records.json')['entries'] if spec.get('demand_bundle') else []
    assert len(inv['sponsor_catalog'])==len(cfg['sponsor_owner_types'])+len(entries)
    body=load(d,'local_body_year.csv');years=range(inv['year_range'][0],inv['year_range'][1]+1)
    assert len(body)==len(years)*len(inv['body_catalog'])
    assert len({(int(r['year']),r['body']) for r in body})==len(body)
    ec=load(d,'ceres_equivalence.json')
    assert ec['ordered_zero_tolerance'] and ec['transaction_counts']==[8798,8798] and ec['event_count']==290
    g=load(d,'growth_checks.json');mc=load(d,'market_checks.json')
    assert g['missing_decisions']==g['body_money_nonzero']==g['total_body_money_nonzero']==g['deposit_nonzero']==0
    assert mc['demand_residuals']==mc['stock_residuals']==mc['price_differences']==0
    for row in load(d,'growth_yearly.csv'):
        raw=row['kernel_callback_residual']
        if raw and F(raw):strict_failures.append(dict(run=name,year=row['year'],residual=raw,disposition='FAIL_EXACT_GLOBAL_MONEY'))
    assert all(F(r['money_residual'])==0 and F(r['money_opening'])+F(r['money_in'])-F(r['money_out'])==F(r['money_closing']) for r in body)
    if spec['market_reference']:assert all(load(d,'exact_control.json').values())
    if spec['control_compare']:
        dif=load(d,'control_comparison.json');assert not any(v for k,v in dif.items() if k!='authored_input_metadata')
        checks[name]={'exact_control':True,'global_money_zero':g['nonzero_kernel_callbacks']==0,'nonzero_kernel_callbacks':g['nonzero_kernel_callbacks'],'kernel_net':g['kernel_net'],'ceres':True,'missing_decisions':0,'body_money_zero':True}
        prim=defaultdict(F);ledger=[]
        for r in sorted(body,key=lambda x:(int(x['year']),x['body'])):
            b=r['body'];start=prim[b];end=F(r['residents'])
            assert end==start+F(r['founders'])+F(r['births'])-F(r['deaths'])-F(r['departures'])
            prim[b]=end
            ledger.append(dict(run=name,year=r['year'],body=b,residents=r['residents'],jobs=exact(jobs(r)),site_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],local_jobs=r['local_jobs'],institutional_jobs='0',institutional_unfunded='0',housing=r['housing_capacity'],arrivals='0',departures=r['departures'],founders=r['founders'],births=r['births'],deaths=r['deaths'],wages_paid='0',opening_residents=exact(start),population_change=exact(end-start),housing_limited=False,housing_spending='0',arrivals_mine='0',arrivals_service='0',arrivals_local='0',arrivals_institutional='0'))
        with gzip.GzipFile(str(d/'bundle_ledger.csv.gz'),'wb',mtime=0) as gz:
            with io.TextIOWrapper(gz,encoding='utf-8',newline='') as f:
                wr=csv.DictWriter(f,fieldnames=list(ledger[0]));wr.writeheader();wr.writerows(ledger)
        checks[name]['population_body_years']=len(ledger);checks[name]['population_nonzero']=0
        continue
    assert g['nonzero_kernel_callbacks']==0 and mc['shared_account_residuals']==0
    if name=="N0":assert all(load(d,"bundle_exact_gate_M7.json").values())
    is_wf=bool(spec.get("workfamily",{}).get("WF"));wfrows={(int(x["year"]),x["body"]):x for x in load(d,"workfamily_body_year.csv")} if is_wf else {}
    cap=load(d,'capital_records.json');capital.SPEC=spec
    capw={(r['year'],r['body']):r for r in cap['wages']}
    lr={r['year']:r for r in cap['learning']}
    if capital.on(spec,'LR'):
        pp.QUOTES={**load(H,'propulsion_quotes.json'),**cap['quote_history']}
    def body_wage(y,b):return F(capw.get((y,b),{}).get('wage',engine['wage_per_job']))
    def divided(n,w):
        with localcontext() as c:
            c.prec=80;return D(n.numerator)/D(n.denominator)/(D(w.numerator)/D(w.denominator))
    m=F(spec['migration_response']);w=F(spec['workforce_fraction']);scale=F(spec['institutional_scale'])
    migration=load(d,'migration_body_year.csv');bykey={(int(r['year']),r['body']):r for r in migration};assert len(bykey)==len(body)
    inst=optional(d,'institutional_body_year.csv');instkey={(int(r['year']),r['body']):r for r in inst}
    assert len(inst)==len(instkey)==((len(years)-1)*len(inv['body_catalog']) if spec['J'] else 0)
    pay=optional(d,'institutional_payments.csv');bodypay=defaultdict(F);sponsorpay=defaultdict(F);assetcounts=defaultdict(int);txids=set();decisions=set();unpaid=defaultdict(set)
    for r in pay:
        y=int(r['year']);b=r['body'];s=r['sponsor'];k=(y,b);assert spec['J'] and spec['X']
        paid=F(r['paid']);due=F(r['due']);assert 0<=paid<=due and paid<=F(r['opening_cash']) and due-paid==F(r['unpaid'])
        assert (F(divided(paid,body_wage(y,b))) if capital.on(spec,'WP') else paid/wage)==F(r['funded_jobs'])
        ids=json.loads(r['asset_ids']);assert len(ids)==int(r['site_asset_count'])
        assetcounts[k]+=len(ids);bodypay[k]+=paid;sponsorpay[y,s]+=paid
        if paid:
            assert r['transaction'] and r['decision_reference'] and r['transaction'] not in txids and r['decision_reference'] not in decisions
            txids.add(r['transaction']);decisions.add(r['decision_reference'])
        if F(r['unpaid']):unpaid[y,s].add(b)
        payments.append(dict(run=name,**r))
    sponsor=load(d,'sponsor_budget_year.csv');sykey={(int(r['year']),r['sponsor']):r for r in sponsor};assert len(sykey)==(len(years)-1)*(len(inv['sponsor_catalog'])-len(entries))+sum(years.stop-r['year'] for r in entries)
    sp=defaultdict(Counter)
    for (y,s),r in sykey.items():
        assert F(r['opening'])+F(r['credits'])-F(r['debits'])==F(r['closing']) and F(r['residual'])==0
        assert F(r['institutional_wages'])==sponsorpay[y,s] and int(r['unpaid_body_count'])==len(unpaid[y,s])
        purposes={k:F(v) for k,v in json.loads(r['credit_purposes']).items()}
        assert sum(purposes.values(),F())==F(r['credits'])
        for k in ('credits','debits','institutional_wages'):sp[s][k]+=F(r[k])
        sp[s]['unpaid_body_years']+=int(r['unpaid_body_count'])
        for k,v in purposes.items():sp[s][k]+=v
        sponsor_year.append(dict(run=name,**r,owner_distributions=exact(purposes.get('OWNER_DISTRIBUTION',F())),public_subsidies=exact(purposes.get('PUBLIC_SUBSIDY',F())),other_inflows=exact(F(r['credits'])-purposes.get('OWNER_DISTRIBUTION',F())-purposes.get('PUBLIC_SUBSIDY',F()))))
    for s,r in sorted(sp.items()):
        first=sykey[min(y for y,spname in sykey if spname==s),s]['opening']
        sponsor_year.append(dict(run=name,year=years.start,sponsor=s,opening=first,credits='0',debits='0',institutional_wages='0',unpaid_body_count=0,closing=first,credit_purposes='{}',residual='0',owner_distributions='0',public_subsidies='0',other_inflows='0'))
        sponsor_summary.append(dict(run=name,sponsor=s,budget_credits=exact(r['credits']),owner_distributions=exact(r['OWNER_DISTRIBUTION']),public_subsidies=exact(r['PUBLIC_SUBSIDY']),other_inflows=exact(r['credits']-r['OWNER_DISTRIBUTION']-r['PUBLIC_SUBSIDY']),all_debits=exact(r['debits']),institutional_wages=exact(r['institutional_wages']),unpaid_body_years=r['unpaid_body_years']))
    housing=optional(d,'housing_growth.csv');hk={(int(r['year']),r['body']):r for r in housing};assert len(hk)==len(housing)
    housing_ids=set();housing_decisions=set()
    for k,r in hk.items():
        K=F(r['capacity_before']);P=F(r['opening_residents']);cost=F(r['cost']);paid=F(r['paid']);delta=F(r['requested_capacity'])
        assert spec.get("housing_growth",False) and P>K*F(spec.get("housing_threshold",bundle["occupancy_threshold"])) and K>0
        assert delta==quant(K*F(spec.get('housing_rate',bundle['housing_growth'])))
        capital.HOUSING_FACTOR=D(lr.get(k[0],{}).get("housing_factor","1"));hb.ACTIVE_YEAR=k[0]
        money_quantum=F(cfg['local_demand']['currency_quantum']['value']);rawcost=delta*F(hb.cost(spec,k[1],r["opening_residents"]))/F(hb.housing_base(spec,bundle['housing_capacity_per_capital']));expected_cost=-((-rawcost)//money_quantum)*money_quantum
        assert cost==expected_cost and paid==(cost if delta and F(r['investment_available'])>=cost else F())
        assert F(r['capacity_after'])==K+(delta if paid else F())
        if paid:
            assert r['transaction'] and r['decision_reference'] and r['transaction'] not in housing_ids and r['decision_reference'] not in housing_decisions
            housing_ids.add(r['transaction']);housing_decisions.add(r['decision_reference'])
    stock=defaultdict(F);yr=defaultdict(Counter)
    for r in sorted(body,key=lambda x:(int(x['year']),x['body'])):
        y=int(r['year']);b=r['body'];key=y,b;a=bykey[key];P=stock[b]+F(r['founders']);K=F(r['housing_capacity'])
        i=instkey.get(key,{})
        requested=F(i.get('requested_jobs','0'));funded=F(i.get('funded_jobs','0'));unfunded=F(i.get('unfunded_jobs','0'));wages=F(i.get('wages_paid','0'))
        if i:
            assert F(i['population_basis'])==stock[b]
            want=stock[b]*F(engine['body_type_jobs_per_resident'][settings['body_type'][b]])*scale
            if capital.on(spec,'AG'):
                with localcontext() as c:
                    c.prec=80;want*=F(capital.job_factor(spec,D(stock[b].numerator)/D(stock[b].denominator)))
            assert requested==want
            assert funded+unfunded==requested and wages==bodypay[key]
            if capital.on(spec,'WP'):
                with localcontext() as c:
                    c.prec=80;assert funded==F(divided(wages,body_wage(y,b)).quantize(D('1e-18'),rounding=ROUND_DOWN))
            else:assert funded*wage==wages
            if requested:assert int(i['site_asset_count'])==assetcounts[key]
        J=jobs(r)+funded;V=max(F(),J-w*P);room=max(F(),K-P);A=F(a['arrivals']);end=F(r['residents'])
        assert F(a['start'])==stock[b] and F(a['founders'])==F(r['founders'])
        expected=m*min(room,V/w)
        if expected and pp.enabled(spec,"PULL"):expected*=F(pp.pull(b,y))
        births=F(r['births']);deaths=F(r['deaths']);depart=F(r['departures']);post=P+A+births-deaths
        if capital.on(spec,'WP'):
            # WP paid-local-job ratios can occupy all 80 working digits.
            # Reproduce the engine's ordered Decimal operations exactly; no tolerance.
            with localcontext() as ctx:
                ctx.prec=demo['decimal_working_precision']
                jd=D(r['site_jobs'])+D(r['inherited_service_jobs'])+D(r['local_jobs'])+D(i.get('funded_jobs','0'))
                pd=D(a['start'])+D(r['founders']);wd=D(spec['workforce_fraction'])
                vd=max(D(0),jd-wd*pd);rd=max(D(0),D(r['housing_capacity'])-pd)
                potential=D(spec['migration_response'])*min(rd,vd/wd)
                if potential and pp.enabled(spec,'PULL'):potential*=pp.pull(b,y)
                expected_d=(potential*D(capw.get((y,b),{}).get('pull','1'))).quantize(q)
                postd=D(a['start'])+(D(r['founders'])+D(a['arrivals']))+D(r['births'])-D(r['deaths'])
                ed=(max(D(0),postd-(jd/wd if spec['WD'] else jd))*D(demo['values']['leaving_share'])).quantize(q)
                assert A==F(expected_d) and F(a['vacancies'])==F(vd) and F(a['housing_room'])==F(rd),(name,key)
                assert end==post-depart and depart==F(ed),(name,key)
                V=F(vd);room=F(rd)
        elif is_wf and key in wfrows:
            wr=wfrows[key]
            assert F(wr["workers"])+F(wr["native_families"])+F(wr["spin_families"])==end==post-depart
            assert A==F(wr["arrivals"]) and births==F(wr["births"]) and deaths==F(wr["deaths"]) and depart==F(wr["departures"])
            assert F(wr["paid_site_jobs"])*F(wr["site_job_rate"])<=F(wr["paid_site_payroll"])
            V=F(a["vacancies"]);room=F(a["housing_room"])
        else:
            assert A==quant(expected) and F(a['vacancies'])==V and F(a['housing_room'])==room,(name,key)
            assert end==post-depart and depart==quant(leaving*max(F(),post-J/w if spec['WD'] else post-J)),(name,key)
        assert F(r['household_income'])==F(r['site_wages'])+F(r['local_wages'])+wages
        housing_row=hk.get(key,{})
        housing_paid=F(housing_row.get('paid','0'))
        if housing_row and not is_wf:assert F(housing_row['opening_residents'])==stock[b] and F(housing_row['capacity_after'])==K
        # Proportional vacancies: workforce allocated in the same proportions as jobs.
        kinds={'mine':F(r['site_jobs']),'service':F(r['inherited_service_jobs']),'local':F(r['local_jobs']),'institutional':funded}
        assert sum(kinds.values(),F())==J
        units=A/F(q);assert units.denominator==1
        alloc={k:0 for k in kinds}
        if A:
            assert J and (V or is_wf)
            portions={k:units*j/J for k,j in kinds.items()}
            alloc={k:int(v) for k,v in portions.items()}
            leftover=int(units)-sum(alloc.values())
            for k in sorted(kinds,key=lambda k:(-(portions[k]-alloc[k]),k))[:leftover]:alloc[k]+=1
        flows={k:F(q)*n for k,n in alloc.items()};assert sum(flows.values(),F())==A
        limited=(a["housing_limited"]=="True") if is_wf else bool(m and V>0 and room<=V/w)
        assert (a['housing_limited']=='True')==limited
        opening=stock[b];stock[b]=end
        rec=dict(run=name,year=y,body=b,residents=r['residents'],jobs=exact(J),site_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],local_jobs=r['local_jobs'],institutional_jobs=exact(funded),institutional_unfunded=exact(unfunded),housing=r['housing_capacity'],arrivals=exact(A),departures=r['departures'],founders=r['founders'],births=r['births'],deaths=r['deaths'],wages_paid=exact(wages),opening_residents=exact(opening),population_change=exact(end-opening),housing_limited=limited,housing_spending=exact(housing_paid),**{'arrivals_'+k:exact(v) for k,v in flows.items()})
        all_arrivals.append(rec)
        if b in engine['comparison_bodies']:detail.append(rec)
        t=yr[y];t['residents']+=end;t['occupied']+=end>=1;t['arrivals']+=A;t['departures']+=depart;t['both']+=bool(A and depart);t['funded']+=funded;t['unfunded']+=unfunded;t['wages']+=wages;t['jobs']+=J;t['founders']+=F(r['founders']);t['births']+=births;t['deaths']+=deaths;t['housing_limited']+=limited;t['housing_spending']+=housing_paid;t['housing_added']+=F(housing_row.get('requested_capacity','0')) if housing_paid else F()
        for k,v in flows.items():t['arrivals_'+k]+=v
    for y,t in sorted(yr.items()):
        annual.append(dict(run=name,year=y,residents=exact(t['residents']),bodies_with_residents=t['occupied'],arrivals=exact(t['arrivals']),departures=exact(t['departures']),both_arrivals_departures=t['both'],institutional_funded_jobs=exact(t['funded']),institutional_unfunded_jobs=exact(t['unfunded']),institutional_wages=exact(t['wages']),total_jobs=exact(t['jobs']),founders=exact(t['founders']),births=exact(t['births']),deaths=exact(t['deaths']),housing_limited_body_years=t['housing_limited'],housing_spending=exact(t['housing_spending']),housing_added=exact(t['housing_added']),sponsor_shortfall_count=sum(bool(unpaid[y,s]) for s in inv['sponsor_catalog']),**{'arrivals_'+k:exact(t['arrivals_'+k]) for k in ('mine','service','local','institutional')}))
    peak=max(F(r['price'])/F(ident['family_price_table'][r['family']]['unit_sale_price']) for r in load(d,'market_yearly.csv'))
    total=lambda k:sum((t[k] for t in yr.values()),F())
    summary.append(dict(run=name,H=spec.get('housing_growth',False),D=spec['frontier_D'],M=spec.get('migration_response'),**{'residents_'+str(y):exact(yr[y]['residents']) for y in settings['report_years']},bodies_2226=yr[years.stop-1]['occupied'],arrivals=exact(total('arrivals')),departures=exact(total('departures')),both=sum(t['both'] for t in yr.values()),housing_limited_body_years=sum(t['housing_limited'] for t in yr.values()),housing_spending=exact(total('housing_spending')),housing_added=exact(total('housing_added')),empty_bodies=','.join(sorted(b for b,v in stock.items() if v<1)),institutional_job_years=exact(total('funded')),unfunded_job_years=exact(total('unfunded')),wages_paid=exact(total('wages')),sponsor_budget_credits=exact(sum((x['credits'] for x in sp.values()),F())),sponsor_all_debits=exact(sum((x['debits'] for x in sp.values()),F())),sponsor_owner_distributions=exact(sum((x['OWNER_DISTRIBUTION'] for x in sp.values()),F())),sponsor_public_subsidies=exact(sum((x['PUBLIC_SUBSIDY'] for x in sp.values()),F())),sponsors_unable_to_pay=sum(x['unpaid_body_years']>0 for x in sp.values()),mine_starts=g['mining_starts'],cash_blocked_site_years=g['blocked_site_years'],max_price_ratio=str(float(peak)),max_price_ratio_exact=str(peak)))
    checks[name]={'exact_control':True if name=='N0' else None,'global_money_zero':True,'body_money_zero':True,'population_body_years':len(body),'population_nonzero':0,'sponsor_budget_years':len(sykey),'sponsor_residuals':0,'wage_payments':len(txids),'housing_payments':len(housing_ids),'missing_decisions':0,'ceres':True,'hidden_field_rejected':True,'market_residuals':0}
name=sys.argv[2];d=H/"runs"/name
# Persist the audited data required for the bundle; completed transient outputs
# are removed only after hashing, never touching a prior experiment or active checkpoint.
if annual:
    write(str(d/'bundle_yearly.csv'),annual)
    write(str(d/'bundle_summary.csv'),summary)
    write(str(d/'bundle_sponsor_summary.csv'),sponsor_summary)
    with gzip.GzipFile(str(d/'bundle_ledger.csv.gz'),'wb',mtime=0) as gz:
        with io.TextIOWrapper(gz,encoding='utf-8',newline='') as f:
            wr=csv.DictWriter(f,fieldnames=list(all_arrivals[0]));wr.writeheader();wr.writerows(all_arrivals)
write(str(d/'bundle_strict_money_failures.csv'),strict_failures,['run','year','residual','disposition'])
(d/'bundle_checks.json').write_text(json.dumps(checks[name],indent=2)+'\n')
keep={'input_identity.json','growth_checks.json','market_checks.json','growth_yearly.csv','progress.log','checkpoint_memory.csv','ceres_equivalence.json','ordered_kernel_digest.json','bundle_exact_gate_G3.json','exact_control.json','control_comparison.json','local_body_year.csv.gz','owner_body_conservation.csv.gz','institutional_payments.csv.gz','housing_growth.csv.gz','housing_growth.csv','sponsor_budget_year.csv.gz','frontier_discounts.json','frontier_discounts.json.gz','bundle_yearly.csv','bundle_summary.csv','bundle_sponsor_summary.csv','bundle_ledger.csv.gz','bundle_strict_money_failures.csv','bundle_checks.json'}
raw=[]
for f in sorted(d.iterdir()):
    if not f.is_file():continue
    with f.open('rb') as h:sha=hashlib.file_digest(h,'sha256').hexdigest()
    raw.append(dict(path=f.name,bytes=f.stat().st_size,sha256=sha,retained=True,private=f.suffix=='.pkl'))
write(str(d/'audited_raw_manifest.csv'),raw)
(d/'COMPACT_DONE.json').write_text(json.dumps({'run':name,'audited':True,'files_hashed':len(raw)})+'\n')
print('COMPACT',name,checks[name],flush=True)
