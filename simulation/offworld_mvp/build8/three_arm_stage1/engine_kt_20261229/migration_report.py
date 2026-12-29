"""Read saved all-body economic histories; verify exact population and money identities."""
from audit_growth import H,cfg,load,show
from collections import Counter,defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from pathlib import Path
import csv,json,hashlib,gzip,sys,subprocess,io
settings=load(H,'migration_settings.json')
assert hashlib.sha256((H/'migration_settings.json').read_bytes()).hexdigest()==cfg['migration']['sha256']
def write(name,rows,fields=None):
    with (H/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def exact(x):return show(F(x))
def jobs(r):return sum((F(r[k]) for k in ('site_jobs','inherited_service_jobs','local_jobs')),F())
def exact_gate(name,reference="W1"):
    d=H/'runs'/name
    if True:
        assert name=='G0' and reference in ('W1','M1')
        # Compare committed public outputs, not mutable working-tree baselines.
        root=H.parents[4]
        prefix=H.parent/('workforce_kt_20261229' if reference=='W1' else 'migration_kt_20261229')/'runs'/reference
        commit='0b1e6b168a6ec03c4ca909e09e09b1fa96af72d6' if reference=='W1' else '9dcb6ae690e1ea42e4b2b6eb40df9020c32649ed'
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
        files=('ordered_kernel_digest.json inventory.json inventory.csv cash_blocks.json site_lifecycle.json owner_funding.json owner_decisions.json expansion_decisions.json selection_decisions.json deposit_events.json deposits_yearly.csv owner_body_conservation.csv owner_yearly.csv local_body_year.csv local_need_year.csv local_capacity_projects.json earmark_receipts.json pooled_spending.json sponsor_limit_blocks.json cumulative_by_year.csv checks.json changes.json additions.json choices.json annual.json maintenance.json price_rows.json market_yearly.csv market_offers.json migration_body_year.csv market_cash_audit.csv earth_account_yearly.csv frontier_sponsor_year.csv frontier_nodes.json frontier_depots.json frontier_discounts.json start_references.json deposit_identity.csv state_transitions.csv').split()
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
    (d/('engine_exact_gate_'+reference+'.json')).write_text(json.dumps(evidence,indent=2)+'\n')
    assert all(evidence.values()),[k for k,v in evidence.items() if not v]
    print('EXACT_GATE',name,reference,len(evidence),'PASS',flush=True)
if len(sys.argv)>1:
    exact_gate(sys.argv[1],'W1');exact_gate(sys.argv[1],'M1');sys.exit(0)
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
for spec in cfg['step6']['runs']:
    name=spec['name'];d=H/'runs'/name;ident=load(d,'input_identity.json')
    assert ident['engine']['sha256']==cfg['engine']['sha256'] and ident['engine_inputs']==engine
    assert ident['migration']['sha256']==cfg['migration']['sha256'] and ident['migration_inputs']==settings
    assert not spec['frontier_D'] and not spec['frontier_S']
    inv=load(d,'inventory.json');assert len(inv['body_catalog'])==90 and len(inv['sponsor_catalog'])==20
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
        continue
    assert g['nonzero_kernel_callbacks']==0 and mc['shared_account_residuals']==0
    if name=='G0':
        for ref in ('W1','M1'):assert all(load(d,'engine_exact_gate_'+ref+'.json').values())
    m=F(spec['migration_response']);w=F(spec['workforce_fraction']);scale=F(spec['institutional_scale'])
    migration=load(d,'migration_body_year.csv');bykey={(int(r['year']),r['body']):r for r in migration};assert len(bykey)==len(body)
    inst=optional(d,'institutional_body_year.csv');instkey={(int(r['year']),r['body']):r for r in inst}
    assert len(inst)==len(instkey)==((len(years)-1)*len(inv['body_catalog']) if spec['J'] else 0)
    pay=optional(d,'institutional_payments.csv');bodypay=defaultdict(F);sponsorpay=defaultdict(F);assetcounts=defaultdict(int);txids=set();decisions=set();unpaid=defaultdict(set)
    for r in pay:
        y=int(r['year']);b=r['body'];s=r['sponsor'];k=(y,b);assert spec['J'] and spec['X']
        paid=F(r['paid']);due=F(r['due']);assert 0<=paid<=due and paid<=F(r['opening_cash']) and due-paid==F(r['unpaid'])
        assert paid/wage==F(r['funded_jobs'])
        ids=json.loads(r['asset_ids']);assert len(ids)==int(r['site_asset_count'])
        assetcounts[k]+=len(ids);bodypay[k]+=paid;sponsorpay[y,s]+=paid
        if paid:
            assert r['transaction'] and r['decision_reference'] and r['transaction'] not in txids and r['decision_reference'] not in decisions
            txids.add(r['transaction']);decisions.add(r['decision_reference'])
        if F(r['unpaid']):unpaid[y,s].add(b)
        payments.append(dict(run=name,**r))
    sponsor=load(d,'sponsor_budget_year.csv');sykey={(int(r['year']),r['sponsor']):r for r in sponsor};assert len(sykey)==(len(years)-1)*len(inv['sponsor_catalog'])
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
        first=sykey[years.start+1,s]['opening']
        sponsor_year.append(dict(run=name,year=years.start,sponsor=s,opening=first,credits='0',debits='0',institutional_wages='0',unpaid_body_count=0,closing=first,credit_purposes='{}',residual='0',owner_distributions='0',public_subsidies='0',other_inflows='0'))
        sponsor_summary.append(dict(run=name,sponsor=s,budget_credits=exact(r['credits']),owner_distributions=exact(r['OWNER_DISTRIBUTION']),public_subsidies=exact(r['PUBLIC_SUBSIDY']),other_inflows=exact(r['credits']-r['OWNER_DISTRIBUTION']-r['PUBLIC_SUBSIDY']),all_debits=exact(r['debits']),institutional_wages=exact(r['institutional_wages']),unpaid_body_years=r['unpaid_body_years']))
    stock=defaultdict(F);yr=defaultdict(Counter)
    for r in sorted(body,key=lambda x:(int(x['year']),x['body'])):
        y=int(r['year']);b=r['body'];key=y,b;a=bykey[key];P=stock[b]+F(r['founders']);K=F(r['housing_capacity'])
        i=instkey.get(key,{})
        requested=F(i.get('requested_jobs','0'));funded=F(i.get('funded_jobs','0'));unfunded=F(i.get('unfunded_jobs','0'));wages=F(i.get('wages_paid','0'))
        if i:
            assert F(i['population_basis'])==stock[b]
            assert requested==stock[b]*F(engine['body_type_jobs_per_resident'][settings['body_type'][b]])*scale
            assert funded+unfunded==requested and funded*wage==wages==bodypay[key]
            if requested:assert int(i['site_asset_count'])==assetcounts[key]
        J=jobs(r)+funded;V=max(F(),J-w*P);room=max(F(),K-P);A=F(a['arrivals']);end=F(r['residents'])
        assert F(a['start'])==stock[b] and F(a['founders'])==F(r['founders'])
        assert A==quant(m*min(room,V/w)) and F(a['vacancies'])==V and F(a['housing_room'])==room,(name,key)
        births=F(r['births']);deaths=F(r['deaths']);depart=F(r['departures']);post=P+A+births-deaths
        assert end==post-depart and depart==quant(leaving*max(F(),post-J/w if spec['WD'] else post-J)),(name,key)
        assert F(r['household_income'])==F(r['site_wages'])+F(r['local_wages'])+wages
        stock[b]=end
        rec=dict(run=name,year=y,body=b,residents=r['residents'],jobs=exact(J),site_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],local_jobs=r['local_jobs'],institutional_jobs=exact(funded),institutional_unfunded=exact(unfunded),housing=r['housing_capacity'],arrivals=exact(A),departures=r['departures'],founders=r['founders'],births=r['births'],deaths=r['deaths'],wages_paid=exact(wages))
        all_arrivals.append(rec)
        if b in engine['comparison_bodies']:detail.append(rec)
        t=yr[y];t['residents']+=end;t['occupied']+=end>=1;t['arrivals']+=A;t['departures']+=depart;t['both']+=bool(A and depart);t['funded']+=funded;t['unfunded']+=unfunded;t['wages']+=wages;t['jobs']+=J
    for y,t in sorted(yr.items()):
        annual.append(dict(run=name,year=y,residents=exact(t['residents']),bodies_with_residents=t['occupied'],arrivals=exact(t['arrivals']),departures=exact(t['departures']),both_arrivals_departures=t['both'],institutional_funded_jobs=exact(t['funded']),institutional_unfunded_jobs=exact(t['unfunded']),institutional_wages=exact(t['wages']),total_jobs=exact(t['jobs'])))
    peak=max(F(r['price'])/F(ident['family_price_table'][r['family']]['unit_sale_price']) for r in load(d,'market_yearly.csv'))
    total=lambda k:sum((t[k] for t in yr.values()),F())
    summary.append(dict(run=name,wd=spec['WD'],scale=spec['institutional_scale'],**{'residents_'+str(y):exact(yr[y]['residents']) for y in settings['report_years']},bodies_2226=yr[years.stop-1]['occupied'],arrivals=exact(total('arrivals')),departures=exact(total('departures')),both=sum(t['both'] for t in yr.values()),institutional_job_years=exact(total('funded')),unfunded_job_years=exact(total('unfunded')),wages_paid=exact(total('wages')),sponsor_budget_credits=exact(sum((x['credits'] for x in sp.values()),F())),sponsor_all_debits=exact(sum((x['debits'] for x in sp.values()),F())),sponsor_owner_distributions=exact(sum((x['OWNER_DISTRIBUTION'] for x in sp.values()),F())),sponsor_public_subsidies=exact(sum((x['PUBLIC_SUBSIDY'] for x in sp.values()),F())),sponsors_unable_to_pay=sum(x['unpaid_body_years']>0 for x in sp.values()),mine_starts=g['mining_starts'],cash_blocked_site_years=g['blocked_site_years'],max_price_ratio=str(float(peak)),max_price_ratio_exact=str(peak)))
    checks[name]={'exact_control':True if name=='G0' else None,'global_money_zero':True,'body_money_zero':True,'population_body_years':len(body),'population_nonzero':0,'sponsor_budget_years':len(sykey),'sponsor_residuals':0,'wage_payments':len(txids),'missing_decisions':0,'ceres':True,'hidden_field_rejected':True,'market_residuals':0}
write('engine_yearly.csv',annual);write('mars_ceres_yearly.csv',detail);write('engine_body_year.csv',all_arrivals);write('engine_summary.csv',summary);write('sponsor_budget_yearly.csv',sorted(sponsor_year,key=lambda r:(r['run'],int(r['year']),r['sponsor'])));write('sponsor_budget_summary.csv',sponsor_summary)
write('institutional_payments.csv',payments,list(payments[0]) if payments else ['run','year','body','sponsor'])
write('strict_money_failures.csv',strict_failures,['run','year','residual','disposition'])
(H/'engine_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
keys=['run','wd','scale',*['residents_'+str(y) for y in settings['report_years']],'bodies_2226','arrivals','departures','both','institutional_job_years','unfunded_job_years','wages_paid','sponsor_budget_credits','sponsor_all_debits','sponsor_owner_distributions','sponsor_public_subsidies','sponsors_unable_to_pay','mine_starts','cash_blocked_site_years','max_price_ratio']
lines=['# Engine WD + J + X — EXPERIMENTAL NONCANON','','All 90 bodies, 20 sponsors, 2026–2226. All authored values PLACEHOLDER. D and S off. Arrivals remain free; no Earth debit. Institutional wages go to households via existing payroll and levy; site assets include idle commissioned sites. Each sponsor pays its proportional share to the available budget and currency denomination; no reallocation or borrowing. Opening population sets job demand, with payment after mine decisions and before local household spending. Budget credits are actual inflows, not accounting profit; owner distributions are separate from public subsidies and other inflows.','', 'Earth-v4 2026, 80 economies: '+', '.join(engine['selected_sectors'])+'; jobs per resident '+engine['jobs_per_resident']+', wage '+engine['wage_per_job']+'. All types use the common Earth rate rather than invented type differences. See hashed engine_settings.json for source-file hashes and aggregates.','','|'+'|'.join(keys)+'|','|'+'|'.join(['---']+['---:']*(len(keys)-1))+'|']
for x in summary:lines.append('|'+'|'.join(str(x[k]) if k in ('run','wd','scale','bodies_2226','both','sponsors_unable_to_pay','mine_starts','cash_blocked_site_years') else format(D(x[k]),'.3f') for k in keys)+'|')
a,b,*j=summary
lines+=['','WD '+('stops' if not b['both'] else 'does not completely stop')+' simultaneous churn ('+str(b['both'])+' body-years vs '+str(a['both'])+') and '+('gains ' if F(b['residents_2226'])>=F(a['residents_2226']) else 'loses ')+format(D(exact(abs(F(b['residents_2226'])-F(a['residents_2226'])))),'.3f')+' residents relative to G0.']
lines+=['','Funded non-mining work at the central scale '+('grows' if F(j[1]['residents_2226'])>F(b['residents_2226']) else 'does not grow')+' settlements relative to WD alone, reaching '+format(D(j[1]['residents_2226']),'.3f')+' residents at '+format(D(j[1]['wages_paid']),'.6f')+' model currency wages over the full clock.','','G0 exact W1 and M1 gates passed; S0 exact Step 4 replay preserves inherited global money failures (no tolerance). See engine_checks.json and strict_money_failures.csv. Ceres equivalence 8,798 transactions and 290 events in all seven runs. All body and sponsor cash bridges and population identities exact.','','Annual data: engine_yearly.csv, mars_ceres_yearly.csv, engine_body_year.csv, sponsor_budget_yearly.csv, sponsor_budget_summary.csv, institutional_payments.csv. First clock year has no campaign callback; no sponsor flows then.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
print('REPORT',len(all_arrivals),len(payments),checks,flush=True)
