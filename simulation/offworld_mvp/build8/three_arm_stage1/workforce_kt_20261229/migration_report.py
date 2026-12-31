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
def exact_gate(name):
    d=H/'runs'/name
    if name=='W0':
        evidence=load(d,'exact_control.json')
        assert all(evidence.values()), evidence
    else:
        assert name=='W1'
        # Compare committed public outputs, not mutable working-tree baselines.
        root=H.parents[4]
        prefix=H.parent/'migration_kt_20261229'/'runs'/'M1'
        commit='9dcb6ae690e1ea42e4b2b6eb40df9020c32649ed'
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
    (d/'workforce_exact_gate.json').write_text(json.dumps(evidence,indent=2)+'\n')
    assert all(evidence.values()),[k for k,v in evidence.items() if not v]
    print('EXACT_GATE',name,len(evidence),'PASS',flush=True)
if len(sys.argv)>1:
    exact_gate(sys.argv[1]);sys.exit(0)
annual=[];detail=[];types=[];limits=[];drops=[];summary=[];checks={};all_arrivals=[];strict_failures=[]
assert load(H/'runs','hidden_field_test.json')['deliberate_hidden_field']=='REJECTED'
for spec in cfg['step6']['runs']:
    name=spec['name'];d=H/'runs'/name
    ident=load(d,'input_identity.json')
    assert ident['migration']['sha256']==cfg['migration']['sha256'] and ident['migration_inputs']==settings
    assert not spec['frontier_D'] and not spec['frontier_S']
    inv=load(d,'inventory.json');assert len(inv['body_catalog'])==90 and len(inv['sponsor_catalog'])==20
    assert set(inv['body_catalog'])==set(settings['body_type'])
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
    # Step 4 has inherited nonzero callback residuals. Preserve and report exactly, never treat as zero.
    if spec['control_compare']:
        dif=load(d,'control_comparison.json');assert not any(v for k,v in dif.items() if k!='authored_input_metadata')
        checks[name]={'hidden_field_rejected':True,'exact_control':True,'global_money_zero':g['nonzero_kernel_callbacks']==0,'nonzero_kernel_callbacks':g['nonzero_kernel_callbacks'],'kernel_net':g['kernel_net'],'ceres':True,'missing_decisions':0,'body_money_zero':True}
        continue
    assert g['nonzero_kernel_callbacks']==0 and mc['shared_account_residuals']==0
    m=F(spec['migration_response']);w=F(spec.get('workforce_fraction',settings['workforce_fraction']))
    migration=load(d,'migration_body_year.csv')
    assert len(migration)==len(body)
    bykey={(int(r['year']),r['body']):r for r in migration};assert len(bykey)==len(body)
    stock=defaultdict(F);previous={};ever=defaultdict(F);total=F();type_counts=defaultdict(F);yr=defaultdict(Counter)
    transitions=defaultdict(set)
    for r in load(d,'state_transitions.csv'):
        if r['state']=='IDLE':transitions[int(r['year']),r['body']].add(r['reason'])
    cash=Counter((int(r['year']),r['body']) for r in load(d,'cash_blocks.json'))
    needs=defaultdict(dict)
    for r in load(d,'local_need_year.csv'):needs[int(r['year']),r['body']][r['need']]=r
    project_body={r['project_id']:r['body'] for r in load(d,'site_lifecycle.json')}
    non_sales=Counter((int(r['year']),project_body[r['project_id']]) for r in load(d,'market_offers.json') if r['result']=='NO_DEMAND_OR_BUYER_CASH')
    quantum=D(1).scaleb(-load(H,'settings.json')['flow_decimal_places'])
    for r in sorted(body,key=lambda x:(int(x['year']),x['body'])):
        y=int(r['year']);b=r['body'];a=bykey[y,b];P=stock[b]+F(r['founders']);K=F(r['housing_capacity']);J=jobs(r)
        V=max(F(),J-w*P);room=max(F(),K-P);raw=m*min(room,V/w)
        with localcontext() as ctx:
            ctx.prec=80
            expected=(D(raw.numerator)/D(raw.denominator)).quantize(quantum)
        assert F(a['start'])==stock[b] and F(a['founders'])==F(r['founders'])
        assert F(a['arrivals'])==F(expected) and F(a['vacancies'])==V and F(a['housing_room'])==room,(name,y,b)
        A=F(a['arrivals']);end=F(r['residents'])
        assert end==P+A+F(r['births'])-F(r['deaths'])-F(r['departures']),(name,y,b)
        limited=bool(m and V>0 and room<=V/w)
        assert (a['housing_limited']=='True')==limited
        if limited:limits.append(dict(run=name,year=y,body=b,body_type=settings['body_type'][b],arrivals=exact(A),housing_room=exact(room),vacancies=exact(V),no_room=room==0))
        if b in previous and ever[b] and J<jobs(previous[b]):
            old=previous[b];components=[]
            for k in ('site_jobs','inherited_service_jobs','local_jobs'):
                if F(r[k])<F(old[k]):components.append(k)
            reasons=sorted(transitions[y,b]);bl=cash[y,b]
            local_evidence={}
            for n,now in needs[y,b].items():
                prior=needs[y-1,b][n]
                if F(now['local_jobs'])<F(prior['local_jobs']):
                    local_evidence[n]={k:[prior[k],now[k]] for k in ('delivered','demand','capacity','spending')}
            drops.append(dict(run=name,year=y,body=b,body_type=settings['body_type'][b],prior_cumulative_arrivals=exact(ever[b]),arrivals=exact(A),jobs_before=exact(jobs(old)),jobs_after=exact(J),site_jobs_change=exact(F(r['site_jobs'])-F(old['site_jobs'])),service_jobs_change=exact(F(r['inherited_service_jobs'])-F(old['inherited_service_jobs'])),local_jobs_change=exact(F(r['local_jobs'])-F(old['local_jobs'])),declining_components=';'.join(components),mine_idle_transitions=';'.join(reasons),cash_blocked=bl,unsold_offer_blocks=non_sales[y,b],local_delivery_evidence=json.dumps(local_evidence,separators=(',',':')),household_spending_before=old['household_spending'],household_spending_after=r['household_spending'],explanation='Site/service jobs follow commissioning and actual sales; local jobs follow funded delivered output. Recorded transitions and cash blocks describe observed mine blockers; no causal claim that migration caused the decline.'))
        stock[b]=end;previous[b]=r;ever[b]+=A;total+=A;typ=settings['body_type'][b];type_counts[typ]+=A
        all_arrivals.append(dict(run=name,year=y,body=b,body_type=typ,start=exact(F(a['start'])),founders=r['founders'],arrivals=exact(A),births=r['births'],deaths=r['deaths'],departures=r['departures'],end=r['residents'],jobs=exact(J),housing=r['housing_capacity'],housing_limited=limited,population_residual='0'))
        q=yr[y];q['residents']+=end;q['occupied']+=end>=1;q['positive']+=end>0;q['arrivals']+=A;q['jobs']+=J;q['housing']+=K;q['founders']+=F(r['founders']);q['births']+=F(r['births']);q['deaths']+=F(r['deaths']);q['departures']+=F(r['departures']);q['both_arrivals_departures']+=bool(A>0 and F(r['departures'])>0)
        if b==settings['report_body']:detail.append(dict(run=name,year=y,body=b,residents=r['residents'],jobs=exact(J),site_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],local_jobs=r['local_jobs'],housing=r['housing_capacity'],arrivals=exact(A),founders=r['founders']))
    for y,q in sorted(yr.items()):annual.append(dict(run=name,year=y,residents=exact(q['residents']),bodies_with_residents=q['occupied'],bodies_positive=q['positive'],arrivals=exact(q['arrivals']),jobs=exact(q['jobs']),housing=exact(q['housing']),founders=exact(q['founders']),births=exact(q['births']),deaths=exact(q['deaths']),departures=exact(q['departures']),both_arrivals_departures=q['both_arrivals_departures']))
    for t,A in sorted(type_counts.items()):types.append(dict(run=name,body_type=t,arrivals=exact(A)))
    types.append(dict(run=name,body_type='TOTAL',arrivals=exact(total)))
    table=ident['family_price_table']
    ratios=[F(r['price'])/F(table[r['family']]['unit_sale_price']) for r in load(d,'market_yearly.csv')]
    peak=max(ratios)
    with localcontext() as ctx:
        ctx.prec=18;peak_display=str(D(peak.numerator)/D(peak.denominator))
    departures=sum((q['departures'] for q in yr.values()),F())
    summary.append(dict(run=name,w=spec['workforce_fraction'],m=spec['migration_response'],**{'residents_'+str(y):exact(yr[y]['residents']) for y in settings['report_years']},bodies_2226=yr[years.stop-1]['occupied'],arrivals=exact(total),departures=exact(departures),departure_arrival_ratio_exact=str(departures/total) if total else 'N/A',departure_arrival_ratio=str(float(departures/total)) if total else 'N/A',both_arrivals_departures=sum(q['both_arrivals_departures'] for q in yr.values()),housing_limit_body_years=sum(r['run']==name for r in limits),housing_limited_bodies=len({r['body'] for r in limits if r['run']==name}),job_drop_body_years=sum(r['run']==name for r in drops),job_drop_bodies=len({r['body'] for r in drops if r['run']==name}),max_price_ratio=peak_display,max_price_ratio_exact=str(peak),cash_blocked_site_years=g['blocked_site_years']))
    checks[name]={'hidden_field_rejected':True,'exact_control':all(load(d,'workforce_exact_gate.json').values()) if name in ('W0','W1') else None,'global_money_zero':True,'body_money_zero':True,'population_body_years':len(body),'population_nonzero':0,'ceres':True,'missing_decisions':0,'market_residuals':0}
write('migration_yearly.csv',annual);write('mars_yearly.csv',detail);write('arrivals_by_type.csv',types);write('housing_limit.csv',limits,list(limits[0]) if limits else ['run','year','body','body_type','arrivals','housing_room','vacancies','no_room']);write('job_declines.csv',drops,list(drops[0]) if drops else ['run','year','body']);write('migration_summary.csv',summary);write('strict_money_failures.csv',strict_failures,['run','year','residual','disposition']);write('arrivals_body_year.csv',all_arrivals)
(H/'migration_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
lines=['# Workforce w only — EXPERIMENTAL NONCANON','', 'All 90 bodies, 20 sponsors, 2026–2226. D and S off. Authored w and m and free arrivals are PLACEHOLDER. The departure rule is unchanged. P includes current founders; arrivals use inherited expected-person precision. Occupied means at least one expected resident. Housing-limited means available room binds before applying m, including zero room.','', '|Run|w|m|2050|2100|2150|2200|2226|Bodies 2226|Arrivals|Departures|D/A|Both arrival and departure body-years|Housing-limited body-years|Job-decline after prior arrivals body-years|Max price ratio|Cash-blocked site-years|','|'+ '|'.join(['---']+['---:']*16)+'|']
keys=['run','w','m',*['residents_'+str(y) for y in settings['report_years']],'bodies_2226','arrivals','departures','departure_arrival_ratio','both_arrivals_departures','housing_limit_body_years','job_drop_body_years','max_price_ratio','cash_blocked_site_years']
for x in summary:
    lines.append('|'+ '|'.join(str(x[k]) if k in ('run','w','m','bodies_2226','both_arrivals_departures','housing_limit_body_years','job_drop_body_years','cash_blocked_site_years') or x[k]=='N/A' else format(D(x[k]),'.3f') for k in keys)+'|')
w1=next(x for x in summary if x['run']=='W1');w3=next(x for x in summary if x['run']=='W3');w4=next(x for x in summary if x['run']=='W4')
cost=F(w1['residents_2226'])-F(w3['residents_2226'])
lines+=['','At m=0.05, w=1 '+('stops' if not w3['both_arrivals_departures'] else 'does not stop')+' simultaneous arrival/departure churn ('+str(w3['both_arrivals_departures'])+' body-years), with a 2226 population cost of '+format(D(exact(cost)),'.3f')+' residents relative to W1.']
lines+=['','## Controls','', 'W0 exact N3 comparison: '+str(len(load(H/'runs/W0','workforce_exact_gate.json')))+' checks, all match. W1 exact committed M1 comparison: '+str(len(load(H/'runs/W1','workforce_exact_gate.json')))+' checks, all match. Input and code identities are intentionally new; run labels and memory/time telemetry are not economic data. No economic tolerance.','All seven Ceres equivalence tests: 8,798 transactions, 290 events, ordered zero tolerance. All body money and workforce population identities exact. Hidden-field tripwire rejected in each runner.','S0 exact Step 4 reproduction preserves inherited global residuals; these are FAIL for strict global money, not rounded or waived. See migration_checks.json and strict_money_failures.csv.','', '## Data','', '- migration_yearly.csv: annual population, arrivals, departures, simultaneous-arrival/departure counts, occupancy.','- mars_yearly.csv: annual Mars residents, jobs, housing, arrivals.','- migration_summary.csv: snapshot, churn ratios, limits and price/cash metrics.','- arrivals_body_year.csv, housing_limit.csv, job_declines.csv: detailed all-body evidence.','- code_hashes.csv and code_diff.patch: full comparison to migration source.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
print('REPORT',len(all_arrivals),len(limits),len(drops),checks,flush=True)
