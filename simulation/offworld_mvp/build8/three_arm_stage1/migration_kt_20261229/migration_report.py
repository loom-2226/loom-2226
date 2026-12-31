"""Read saved all-body economic histories; verify exact population and money identities."""
from audit_growth import H,cfg,load,show
from collections import Counter,defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from pathlib import Path
import csv,json,hashlib,gzip
settings=load(H,'migration_settings.json')
assert hashlib.sha256((H/'migration_settings.json').read_bytes()).hexdigest()==cfg['migration']['sha256']
def write(name,rows,fields=None):
    with (H/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def exact(x):return show(F(x))
def jobs(r):return sum((F(r[k]) for k in ('site_jobs','inherited_service_jobs','local_jobs')),F())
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
    m=F(spec['migration_response']);w=F(settings['workforce_fraction'])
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
        q=yr[y];q['residents']+=end;q['occupied']+=end>=1;q['positive']+=end>0;q['arrivals']+=A;q['jobs']+=J;q['housing']+=K;q['founders']+=F(r['founders']);q['births']+=F(r['births']);q['deaths']+=F(r['deaths']);q['departures']+=F(r['departures'])
        if b==settings['report_body']:detail.append(dict(run=name,year=y,body=b,residents=r['residents'],jobs=exact(J),site_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],local_jobs=r['local_jobs'],housing=r['housing_capacity'],arrivals=exact(A),founders=r['founders']))
    for y,q in sorted(yr.items()):annual.append(dict(run=name,year=y,residents=exact(q['residents']),bodies_with_residents=q['occupied'],bodies_positive=q['positive'],arrivals=exact(q['arrivals']),jobs=exact(q['jobs']),housing=exact(q['housing']),founders=exact(q['founders']),births=exact(q['births']),deaths=exact(q['deaths']),departures=exact(q['departures'])))
    for t,A in sorted(type_counts.items()):types.append(dict(run=name,body_type=t,arrivals=exact(A)))
    types.append(dict(run=name,body_type='TOTAL',arrivals=exact(total)))
    table=ident['family_price_table']
    ratios=[F(r['price'])/F(table[r['family']]['unit_sale_price']) for r in load(d,'market_yearly.csv')]
    peak=max(ratios)
    with localcontext() as ctx:
        ctx.prec=18;peak_display=str(D(peak.numerator)/D(peak.denominator))
    summary.append(dict(run=name,m=spec['migration_response'],**{'residents_'+str(y):exact(yr[y]['residents']) for y in settings['report_years']},bodies_2226=yr[years.stop-1]['occupied'],arrivals=exact(total),departures=exact(sum((q['departures'] for q in yr.values()),F())),housing_limit_body_years=sum(r['run']==name for r in limits),housing_limited_bodies=len({r['body'] for r in limits if r['run']==name}),job_drop_body_years=sum(r['run']==name for r in drops),job_drop_bodies=len({r['body'] for r in drops if r['run']==name}),max_price_ratio=peak_display,max_price_ratio_exact=str(peak),cash_blocked_site_years=g['blocked_site_years']))
    checks[name]={'hidden_field_rejected':True,'exact_control':all(load(d,'exact_control.json').values()) if spec['market_reference'] else None,'global_money_zero':True,'body_money_zero':True,'population_body_years':len(body),'population_nonzero':0,'ceres':True,'missing_decisions':0,'market_residuals':0}
write('migration_yearly.csv',annual);write('mars_yearly.csv',detail);write('arrivals_by_type.csv',types);write('housing_limit.csv',limits,list(limits[0]) if limits else ['run','year','body','body_type','arrivals','housing_room','vacancies','no_room']);write('job_declines.csv',drops,list(drops[0]) if drops else ['run','year','body']);write('migration_summary.csv',summary);write('strict_money_failures.csv',strict_failures,['run','year','residual','disposition']);write('arrivals_body_year.csv',all_arrivals)
(H/'migration_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
lines=['# Migration M only — EXPERIMENTAL NONCANON','', 'All 90 bodies, 20 sponsors, 2026–2226. D and S off. All new authored values PLACEHOLDER. Arrivals free: no ships/seats/cash and no Earth population debit. P includes current founders. Arrival flows rounded to existing 18-place expected-person representation; all stock identities checked with exact rational arithmetic. Housing-limited means room binds the pre-multiplier formula, including zero room. Bodies with residents uses inherited >=1 expected resident threshold; positive fractional count provided separately.','', '|Run|m|2050|2100|2150|2200|2226|Bodies 2226|Arrivals|Max price ratio|Cash-blocked site-years|','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for x in summary:
    lines.append('|'+ '|'.join(str(x[k]) if k in ('run','m','bodies_2226','cash_blocked_site_years') else format(D(x[k]),'.3f') for k in ['run','m',*['residents_'+str(y) for y in settings['report_years']],'bodies_2226','arrivals','max_price_ratio','cash_blocked_site_years'])+'|')
lines+=['','## Controls','', 'M0 exact comparisons against committed N3: '+str(len(load(H/'runs/M0','exact_control.json')))+', all match. New authored input identity and migration observation sidecar are intentionally new; original economic hashes and outputs are unchanged.','All six Ceres equivalence tests: 8,798 transactions, 290 events, ordered zero tolerance. All body money and migration population identities exact. Hidden-field tripwire rejected in every successful runner.','S0 exact Step 4 reproduction preserves inherited global residuals; these are FAIL for strict global money, not rounded or waived. See migration_checks.json and strict_money_failures.csv for every exact failing year.','', '## Data','', '- migration_yearly.csv: all runs yearly population and occupancy.','- mars_yearly.csv: requested body yearly jobs, population, housing and arrivals.','- arrivals_by_type.csv and arrivals_body_year.csv: all body/type flows.','- housing_limit.csv: every room-binding body-year, including zero room.','- job_declines.csv: every job drop following prior migration, with component changes, actual mine transition/cash-block records and local spending. This is descriptive, not a causal attribution to migration.','- migration_summary.csv: snapshots and price/cash metrics.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
print('REPORT',len(all_arrivals),len(limits),len(drops),checks,flush=True)
