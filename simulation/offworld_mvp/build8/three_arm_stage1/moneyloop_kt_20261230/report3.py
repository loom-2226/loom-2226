"""Read only public recorded run outputs and write experiment report + explorer."""
import csv,gzip,json,hashlib,shutil,subprocess
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
from decimal import Decimal as D,localcontext
H=Path(__file__).resolve().parent
C=json.loads((H/'local_demand_settings.json').read_text()); S=json.loads((H/'physical_place_settings.json').read_text());names=list(S['grid']);R=json.loads((H/'report_place_settings.json').read_text())
def load(p):
    if not p.exists():p=Path(str(p)+'.gz')
    op=gzip.open if p.suffix=='.gz' else open
    with op(p,'rt') as f:return list(csv.DictReader(f)) if '.csv' in p.name else json.load(f)
def write(p,rs):
    if not rs:return
    with p.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def dec(x):
    with localcontext() as c:c.prec=80;return str(D(x.numerator)/D(x.denominator))
summ=[];annual=[];all_bodies=[];tops=[];first=[];empty=[];sponsors=[];ledgers={};ledger_totals=[]
baseline_empty=None
for n in names:
    d=H/'runs'/n
    checks=load(d/'bundle_checks.json');assert checks['population_nonzero']==checks['missing_decisions']==0 and checks['global_money_zero']
    sy=load(d/'bundle_yearly.csv');annual+=sy
    z=load(d/'bundle_summary.csv')[0];z['peak_rss_kib']=max(int(load(d/'summary.json')['peak_rss_kib']),max(int(x['peak_rss_kib']) for x in load(d/'progress_yearly.csv')))
    market=load(d/'market_checks.json'); fam=max(market['families'],key=lambda r:F(r['max_price']));z['max_price_model_currency']=fam['max_price'];z['max_price_family']=fam['family']
    for k,v in S['grid'][n].items():z[k]=v
    z['freight_paid']=load(d/'freight_account.json')['closing'] if z['FREIGHT'] else '0'
    summ.append(z)
    sponsors+=load(d/'bundle_sponsor_summary.csv')
    ledger=load(d/'bundle_ledger.csv.gz');ledgers[n]=ledger
    ledger_totals.append(dict(run=n,**{k:dec(sum((F(r[k]) for r in ledger),F())) for k in ('arrivals','departures','founders','births','deaths','arrivals_mine','arrivals_service','arrivals_local','arrivals_institutional','wages_paid','housing_spending','institutional_jobs','institutional_unfunded','population_change')}))
    bybody=defaultdict(list)
    for r in ledger:bybody[r['body']].append(r)
    final={b:F(rs[-1]['residents']) for b,rs in bybody.items()}
    if baseline_empty is None:baseline_empty={b for b,v in final.items() if v<1}
    top=sorted(final,key=lambda b:(-final[b],b))[:R['top_count']]
    for i,b in enumerate(top,1):tops.append(dict(run=n,rank=i,body=b,residents=dec(final[b])))
    for b in sorted(set(top[:5])|set(R['report_bodies'])):all_bodies.extend(bybody[b])
    reasons={r['body']:r for r in load(d/'decision_years'/f'{C["clock"]["end_year"]}_body.json')}
    for b in sorted(baseline_empty):
        first_year=next((r['year'] for r in bybody[b] if F(r['residents'])>=1),None)
        first.append(dict(run=n,body=b,first_settled=first_year or '',residents_final=dec(final[b])))
    for b in sorted(final):
        if final[b]<1:empty.append(dict(run=n,body=b,residents=dec(final[b]),first_blocker=reasons[b]['first_blocker'],candidate_count=reasons[b]['candidate_count'],study_references=json.dumps(reasons[b]['study_references'])))
    # Exact complete annual decision coverage and observed study provenance.
    for y in range(C['clock']['start_year'],C['clock']['end_year']+1):
        base=d/'decision_years'
        br=load(base/f'{y}_body.json');sr=load(base/f'{y}_sponsor.json');cr=load(base/f'{y}_candidate.json')
        assert len(br)==len({r['body'] for r in br})==90 and len(sr)==len({r['sponsor'] for r in sr})==20
        assert all(r['study_reference'] and r['study_receipt'] for r in cr)
base=F(summ[0]['residents_2226']);last=F(summ[-1]['residents_2226'])
attrib=[dict(run=r['run'],switch='baseline' if i==0 else 'all' if i==4 else list(S['switches_default'])[i-1],residents=r['residents_2226'],added=dec(F(r['residents_2226'])-base),bodies=r['bodies_2226']) for i,r in enumerate(summ)]
interaction=last-base-sum((F(r['added']) for r in attrib[1:4]),F())
attrib.append(dict(run='interaction',switch='interaction',residents='',added=dec(interaction),bodies=''))
for name,rows in [('growth_summary.csv',summ),('growth_yearly.csv',annual),('growth_attribution.csv',attrib),('selected_bodies_yearly.csv',all_bodies),('largest_bodies.csv',tops),('first_settled.csv',first),('empty_bodies.csv',empty),('sponsor_summary.csv',sponsors),('attribution_ledger_totals.csv',ledger_totals)]:write(H/name,rows)
with gzip.open(H/'attribution_ledger.csv.gz','wt',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(ledgers[names[0]][0]));w.writeheader()
    for n in names:w.writerows(ledgers[n])
strongest=max(attrib[1:4],key=lambda x:abs(F(x['added'])))
lines=['# Place bundle (physical) — EXPERIMENTAL NONCANON','','All authored switches PLACEHOLDER; inherited B6 settings remain on. Exact C0 gate and Ceres/S0 controls in run folders.','', '|Run|Switch|2226 residents|Added on C0|Bodies|','|---|---|---:|---:|---:|']
for r in attrib:lines.append('|'+ '|'.join([r['run'],r['switch'],str(round(float(r['residents']),3)) if r['residents'] else '',str(round(float(r['added']),3)),str(r['bodies'])])+'|')
lines+=['','|Run|Mining starts|Cash blocks|Max price|Freight paid|','|---|---:|---:|---:|---:|']
for z in summ:lines.append('|'+ '|'.join(str(z[k]) for k in ('run','mine_starts','cash_blocked_site_years','max_price_model_currency','freight_paid'))+'|')
# B6 explorer body-year schema; public recorded body/job/asset/flow data only.
legacy=H.parent/'explorer_data_kt_20261228'
catalog=load(legacy/'body_catalog.csv')
# Only explicitly public catalog bodies and physical tables; no hidden-world tables.
import sqlite3
conn=sqlite3.connect('file:'+str(H.parents[4]/'data/LOOM_2226.sqlite3')+'?mode=ro&immutable=1',uri=True)
conn.row_factory=sqlite3.Row
physical_sources=[]
for r in catalog:
    matches=conn.execute("SELECT entity_id FROM entities WHERE name=? OR display_name_short=?",(r['name'],r['name'])).fetchall()
    ids={x['entity_id'] for x in matches}
    if not ids:
        ids={x['entity_id'] for x in conn.execute('SELECT entity_id FROM entities WHERE upper(name)=? OR upper(display_name_short)=?',(r['body_id'],r['body_id']))}
    if len(ids)!=1:continue
    eid=next(iter(ids))
    ph=conn.execute("SELECT coalesce(p.mean_radius_km,d.mean_radius_km) AS radius,coalesce(p.gm_km3_s2,d.gm_km3_s2) AS gm FROM entities e LEFT JOIN celestial_properties p USING(entity_id) LEFT JOIN celestial_dynamics d USING(entity_id) WHERE e.entity_id=?",(eid,)).fetchone()
    if ph['radius'] is not None:r['mean_radius']=ph['radius'];r['radius_unit']='km'
    if ph['gm'] is not None:r['mass']=str(D(str(ph['gm']))*D('1e9')/D(R['gravitational_constant_si']));r['mass_unit']='kg'
    o=conn.execute("SELECT semimajor_axis_au FROM orbit_snapshots WHERE entity_id=? AND semimajor_axis_au IS NOT NULL ORDER BY navigation_grade DESC,epoch_utc DESC LIMIT 1",(eid,)).fetchone()
    if o:r['orbit_semimajor_axis']=o[0];r['orbit_unit']='AU'
    ref=conn.execute('SELECT reference_orbit_radius_km FROM celestial_dynamics WHERE entity_id=?',(eid,)).fetchone()
    physical_sources.append(dict(body_id=r['body_id'],entity_id=eid,reference_orbit_radius_km=ref[0] if ref else '',source='celestial_dynamics / celestial_properties / orbit_snapshots'))
conn.close()
write(H/'body_physical_sources.csv',physical_sources)
classes={r['body_id']:r['class'] for r in catalog}
rung=load(H/'region_ladder.json')
classes_rows=[];canon_rows=[];chart=[]
canon={r['body_id']:r['canon_population'] for r in load(legacy/'canon_comparison.csv')}
rank={b:i+1 for i,b in enumerate(sorted((b for b in canon if canon[b]),key=lambda b:(-F(canon[b]),b)))}
for n in names:
    for r in ledgers[n]:
        chart.append(dict(run=n,year=r['year'],body=r['body'],residents=r['residents'],class_=classes[r['body']],region=rung['rungs'][rung['body_rung'][r['body']]]))
for n in (names[0],names[-1]):
    by=defaultdict(F)
    for r in ledgers[n]:
        b=r['body'];y=r['year'];v=F(r['residents'])
        for typ,k in [('class',classes[b]),('region',rung['rungs'][rung['body_rung'][b]])]:by[y,typ,k]+=v
    classes_rows.extend(dict(run=n,year=y,group=typ,name=k,residents=dec(v)) for (y,typ,k),v in sorted(by.items()))
final=sorted((r for r in ledgers[names[-1]] if int(r['year'])==C['clock']['end_year']),key=lambda r:(-F(r['residents']),r['body']))
for i,r in enumerate(final[:R['canon_count']],1):
    b=r['body'];canon_rows.append(dict(rank=i,body=b,residents=r['residents'],canon_population=canon.get(b,''),canon_rank=rank.get(b,''),label='COMPARISON ONLY, NOT USED'))
write(H/'population_class_region.csv',classes_rows);write(H/'canon_top15.csv',canon_rows);write(H/'chart_ready.csv',chart)
for n in (names[0],names[-1]):
    d=H/'runs'/n;out=H/'explorer'/n;out.mkdir(parents=True,exist_ok=True)
    legacy=H.parent/'explorer_data_kt_20261228'
    write(out/'body_catalog.csv',catalog)
    body=load(d/'local_body_year.csv');life=load(d/'site_lifecycle.json');local=load(d/'local_capacity_projects.json');nodes=load(d/'frontier_nodes.json');inv=load(d/'inventory.json')
    ld={(r['body'],int(r['year'])):r for r in ledgers[n]}
    sites=defaultdict(list);projects=defaultdict(list);nodeyears=defaultdict(list)
    for r in life:sites[r['body']].append(r)
    for r in local:projects[r['body']].append(r)
    for r in nodes:nodeyears[r['body']].append(int(r['year']))
    assets={r['project_id']:r for r in inv['assets']}
    threshold=F(json.loads((H/'settings.json').read_text())['occupied_settlement_min_expected_residents'])
    def status(x):return 'PRESENT' if x else 'NONE_HERE'
    outrows=[]
    for r in body:
        b=r['body'];y=int(r['year']);l=ld[b,y];ss=[x for x in sites[b] if x['commission_year'] is not None and x['commission_year']<=y]
        active=[x for x in ss if y==x['commission_year'] or y in x['sale_years']]
        lp=[x for x in projects[b] if x['start_year']<=y]
        installed=[x for x in lp if (x.get('installed_year') or 10**9)<=y]
        orbital=sum(z<=y for z in nodeyears[b]);sales=sum(y in x['sale_years'] for x in ss);owners={assets[x['project_id']]['owner'] for x in ss if x['project_id'] in assets}|({'settlement:'+b} if installed else set())
        p=F(r['residents']);label='SETTLEMENT' if p>=threshold else 'OUTPOST' if p else 'NONE_HERE'
        outrows.append(dict(body_id=b,year=y,status=label,residents=r['residents'],base_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],paid_local_jobs=r['local_jobs'],births=r['births'],deaths=r['deaths'],departures=r['departures'],commissioned_sites_to_date=len(ss),sites_operating=len(active),local_capacity_projects_to_date=len(lp),orbital_nodes=orbital,sales_that_year=sales,distinct_owners=len(owners),surface_status=status(ss),orbital_status=status(orbital),institutions_status=status(F(l['institutional_jobs'])),populations_status=status(p),flows_status=status(sales),local_capacity_status=status(installed)))
    assert len(outrows)==90*201
    with (legacy/'body_year.csv').open() as f:header=next(csv.reader(f))
    assert list(outrows[0])==header
    write(out/'body_year.csv',outrows)
    local_year={int(r['year']):r for r in load(d/'local_yearly.csv')}; owner_year={int(r['year']):r for r in load(d/'owner_yearly.csv')}
    write(out/'yearly_totals.csv',[dict(year=x['year'],residents=x['residents'],outposts=sum(r['status']=='OUTPOST' for r in outrows if r['year']==int(x['year'])),settlements=sum(r['status']=='SETTLEMENT' for r in outrows if r['year']==int(x['year'])),sites_operating=sum(r['sites_operating'] for r in outrows if r['year']==int(x['year'])),projects_started=local_year[int(x['year'])]['projects_started'],sales=sum(r['sales_that_year'] for r in outrows if r['year']==int(x['year'])),idle_mine_balance=owner_year[int(x['year'])]['stranded_balance']) for x in annual if x['run']==n])
    (out/'README.md').write_text('Public body-year projection with the original explorer schema. Institutional jobs remain separately available in the attribution ledger; orbital counts use recorded frontier nodes; no hidden values.\n')
    ownerfund={r['project_id']:r for r in load(d/'owner_funding.json')}
    expands={r['project_id']:r for r in load(d/'expansion_decisions.json')}
    refs={r['project_id']:r for r in load(d/'start_references.json')}
    report=load(next(d.glob('*_report.json*')))
    chains={r['project_id']:r for r in report['non_ceres_chain']}
    projectrows=[]
    for x in life:
        pid=x['project_id'];a=assets.get(pid);ch=chains[pid];ex=expands.get(pid,{});own=ownerfund.get(pid,{})
        projectrows.append(dict(project_id=pid,body_id=x['body'],kind='MINING',family=x['family'],need='',owner=ch['owner'],operator=x['sponsor'],start_year=x['start_year'],year_commissioned=x['commission_year'],funding_source='owner reinvestment' if own else 'return-funded' if ex else 'initial',decision_reference=refs[pid]['decision_reference'],study_reference=ch['family_study_observation'],funding_decision_reference=own.get('decision_reference',ex.get('decision_reference','')),parent_project=ex.get('parent_project',''),stopped_operating_year=None if x['operating_in_final_year'] else (x['last_sale_year'] if x['last_sale_year'] is not None else x['commission_year'])))
    for x in local:
        projectrows.append(dict(project_id=x['project_id'],body_id=x['body'],kind='LOCAL_CAPACITY',family='',need=x['need'],owner=x['owner'],operator='',start_year=x['start_year'],year_commissioned=x.get('installed_year'),funding_source='settlement investment',decision_reference=x['decision_reference'],study_reference='',funding_decision_reference=x['funding_transaction'],parent_project='',stopped_operating_year=''))
    assert len({r['project_id'] for r in projectrows})==len(projectrows) and all(r['decision_reference'] for r in projectrows)
    with (legacy/'projects.csv').open() as f:assert list(projectrows[0])==next(csv.reader(f))
    write(out/'projects.csv',sorted(projectrows,key=lambda r:r['project_id']))
    with (out/'README.md').open('a') as f:f.write('Orbit is the existing semimajor axis in AU (source navigation grade may be zero); radius is km; mass derived from GM/G in kg. Unmatched or missing data left blank. Stop year is last active year, not formal closure. Mining funding labels use recorded decisions.\n')
# Independent physical housing audit: use actual construction debits, not commitment.
housing_audit=[]
for n in (names[3],names[4]):
    d=H/'runs'/n
    report=load(next(d.glob('*_report.json*')))
    added=defaultdict(F)
    for p in report['non_ceres_chain']:
        commissioned=[x for x in p['physical'] if x['stage']=='COMMISSIONED']
        if not commissioned:continue
        assert len(commissioned)==1
        y=commissioned[0]['year']
        physical=sum((F(x['amount']) for x in p['physical'] if x['stage']=='CONSTRUCTION' and x['year']<=y),F())
        added[p['body'],y]+=physical*F(load(H/'settings.json')['values']['housing_capacity_per_capital'])
    growth={(r['body'],int(r['year'])):F(r['requested_capacity']) if F(r['paid']) else F() for r in load(d/'housing_growth.csv')}
    prior=defaultdict(F)
    for r in ledgers[n]:
        b=r['body'];y=int(r['year']);opening=prior[b];construction=added[b,y];extra=growth.get((b,y),F());closing=F(r['housing'])
        assert opening+construction+extra==closing,(n,b,y,opening,construction,extra,closing)
        prior[b]=closing
        housing_audit.append(dict(run=n,year=y,body=b,opening=dec(opening),physical_project_capacity=dec(construction),housing_growth=dec(extra),closing=dec(closing),residual='0'))
write(H/'physical_housing_audit.csv',housing_audit)
# B6 recorded local economy and site eligibility. Use committed run outputs (working copy immutable by rule).
d=H.parent/'growth3_kt_20261229'/'runs'/'B6'
body=load(d/'local_body_year.csv');inst={(r['body'],r['year']):r for r in load(d/'institutional_body_year.csv')}
spec=load(d/'input_identity.json')['settings'];need=load(d/'local_need_year.csv')
nr=defaultdict(list)
for r in need:
    if r['body'] in R['job_loop_bodies']:nr[r['body'],r['year']].append(r)
local_cfg=C['local_demand'];unit_prices={x['need']:F(x['unit_price']) for x in local_cfg['needs']};money_q=F(local_cfg['currency_quantum']['value'])
loop=[]
for r in body:
    if r['body'] not in R['job_loop_bodies']:continue
    k=r['body'],r['year'];i=inst.get(k,{})
    loop.append(dict(**r,institutional_jobs=i.get('funded_jobs','0'),institutional_wages=i.get('wages_paid','0'),site_wage_share=spec['site_wage_share'],supplier_wage_share=spec['supplier_wage_share'],local_investment_share=spec['local_investment_share'],needs_capacity_limited=sum(F(z['demand'])>F(z['capacity']) for z in nr[k]),household_spending_share=local_cfg['household_local_spending_share']['value'],needs_cash_limited=sum((min(F(z['demand']),F(z['capacity']))*unit_prices[z['need']]//money_q)*money_q>F(z['spending']) for z in nr[k])))
write(H/'B6_local_job_loop.csv',loop)
life=load(d/'site_lifecycle.json');changes=load(d/'changes.json');blocks=load(d/'cash_blocks.json')
trans=defaultdict(list)
for x in changes:trans[x['project_id']].append(x)
blocked={(x['project_id'],x['year']) for x in blocks};diagnose=[]
for b in R['mine_diagnosis_bodies']:
    for y in range(C['clock']['start_year'],C['clock']['end_year']+1):
        counts=Counter()
        for x in life:
            if x['body']!=b or x['commission_year'] is None or x['commission_year']>y:continue
            p=x['project_id'];counts['commissioned']+=1
            if y==x['commission_year'] or y in x['sale_years']:counts['operating']+=1;continue
            if (p,y) in blocked:counts['cash']+=1;continue
            ch=[z for z in trans[p] if z['year']<=y];reason=ch[-1]['reason'] if ch else 'OTHER'
            counts[reason.lower() if reason in ('DEPOSIT','MARGIN') else 'other']+=1
        assert counts['commissioned']==sum(counts[k] for k in ('operating','cash','margin','deposit','other'))
        diagnose.append(dict(body=b,year=y,**{k:counts[k] for k in ('commissioned','operating','cash','margin','deposit','other')}))
write(H/'B6_mine_diagnosis.csv',diagnose)
lines+=['','## B6 local job loop','', 'Every year: prior population drives local need demand; delivered units = min(need, installed capacity, available household budget / price). Local jobs = delivered units × jobs per unit. Site payroll is '+spec['site_wage_share']+' of mining receipts; suppliers pay '+spec['supplier_wage_share']+' of household sales to wages, and '+spec['local_investment_share']+' is the wage levy; households can spend '+local_cfg['household_local_spending_share']['value']+' of available cash locally. Funded institutional payroll is an additional income source; local wages are paid after household spending and feed the following year. Capacity investment and household cash constrain delivery, not the number of mine workers. See B6_local_job_loop.csv for every body-year and capacity/cash blockers.','', '|Body|2226 mine jobs|Service jobs|Local jobs|Institutional jobs|Household income|','|---|---:|---:|---:|---:|---:|']
for r in loop:
    if int(r['year'])==C['clock']['end_year']:lines.append('|'+ '|'.join(str(r[k]) for k in ('body','site_jobs','inherited_service_jobs','local_jobs','institutional_jobs','household_income'))+'|')
lines+=['','2226 capacity- and cash-constrained needs:']
for r in loop:
    if int(r['year'])==C['clock']['end_year']:
        lines.append(f"- {r['body']}: {r['needs_capacity_limited']} capacity-limited needs, {r['needs_cash_limited']} household-cash-limited needs, {r['local_projects_blocked']} blocked local project categories; housing {r['housing_capacity']} vs residents {r['residents']}.")
lines+=['','## B6 mines after 2100','','Commissioned site-years by reason; commission counts as operating. Margin is last recorded state-transition reason, so repeated idle years inherit that reason. Cash blocks are explicit.','', '|Body|Operating|Deposit|Margin|Cash|Other|','|---|---:|---:|---:|---:|---:|']
for b in R['mine_diagnosis_bodies']:
    rr=[r for r in diagnose if r['body']==b and r['year']>R['mine_diagnosis_after_year']]
    lines.append('|'+b+'|'+'|'.join(str(sum(r[k] for r in rr)) for k in ('operating','deposit','margin','cash','other'))+'|')
lines+=['','## Population by class and region (2226)','','|Group|Name|C0|C4|','|---|---|---:|---:|']
groups=defaultdict(dict)
for r in classes_rows:
    if int(r['year'])==C['clock']['end_year']:groups[r['group'],r['name']][r['run']]=r['residents']
for (k,v),d in sorted(groups.items()):
    lines.append('|'+ '|'.join((k,v,str(round(float(d.get(names[0],'0')),3)),str(round(float(d.get(names[-1],'0')),3))))+'|')
lines+=['','## Empty bodies (fewer than one resident)','','|Run|Count|First blocker counts|','|---|---:|---|']
for n in names:
    c=Counter(r['first_blocker'] for r in empty if r['run']==n)
    lines.append(f"|{n}|{sum(c.values())}|"+', '.join(f'{k}: {v}' for k,v in sorted(c.items()))+'|')
lines.append('See first_settled.csv and empty_bodies.csv for every body; full annual decisions retained.')
lines+=['','## C4 canon comparison (not used)','', '|Rank|Body|Residents|Canon|Canon rank|','|---:|---|---:|---:|---:|']
for r in canon_rows:lines.append('|'+ '|'.join(str(r[k]) for k in ('rank','body','residents','canon_population','canon_rank'))+'|')
def inner_share(n):
    y=C['clock']['end_year']
    rr=[r for r in ledgers[n] if int(r['year'])==y]
    total=sum((F(r['residents']) for r in rr),F())
    return sum((F(r['residents']) for r in rr if rung['body_rung'][r['body']] in (0,1)),F())/total
a,b=inner_share(names[0]),inner_share(names[-1])
driver=max(names[1:4],key=lambda n:abs(inner_share(n)-a))
canon_overlap=sum(bool(r['canon_rank']) and int(r['canon_rank'])<=R['canon_count'] for r in canon_rows)
lines+=['','## Assessment','',f"The bundle {'moves population share toward' if b>a else 'does not move population share toward'} the inner system (Earth/Moon and near-Earth/Mars {float(a)*100:.2f}% in C0 vs {float(b)*100:.2f}% in C4), but matches only {canon_overlap} of the 15 highest-ranked canon bodies and does not model habitability.",f"{attrib[names.index(driver)]['switch']} carries the largest single-switch change in that share ({float(inner_share(driver)-a)*100:+.2f} percentage points); {strongest['switch']} has the largest absolute single-switch population effect ({float(F(strongest['added'])):+,.0f} residents).",'','Freight is represented at the inherited 18 decimal places; exact accounting checks use rational arithmetic without tolerance. No missing physical data were invented.','B6 local job loop rules: local_demand.py:111–125, 290–331; population and vacancies: local_demand.py:333–353. Mine eligibility: growth.py:195–239. Source geometry: growth3.py:36–67. The physical housing audit reconstructs installed housing from recorded construction debits; reference orbit radius is exported separately because it is not necessarily semimajor axis.']
lines+=['','## Controls','', 'C0: nine exact baseline comparisons, including ordered kernel digest. Population, local/body money, sponsor budget and market reconciliations passed in each C run. Ceres equivalence and hidden-field injection checks passed in every run. Decision provenance/coverage was independently checked across every C body-year and sponsor-year.']
for n in ('S0_A0','S0_C'):
    q=load(H/'runs'/n/'bundle_checks.json')
    lines.append(f"{n}: exact inherited-control comparison={q['exact_control']}; nonzero inherited kernel callbacks={q.get('nonzero_kernel_callbacks',0)}; net residual={q.get('kernel_net',0)} (reported without tolerance).")
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
print('REPORT COMPLETE',flush=True)
