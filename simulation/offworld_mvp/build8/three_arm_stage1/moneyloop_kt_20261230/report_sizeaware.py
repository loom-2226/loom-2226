"""Read only public recorded run outputs and write experiment report + explorer."""
import csv,gzip,json,hashlib,shutil,subprocess
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
from decimal import Decimal as D,localcontext
H=Path(__file__).resolve().parent
C=json.loads((H/'local_demand_settings.json').read_text()); S=json.loads((H/'physical_place_settings.json').read_text());HS=json.loads((H/'habitat_settings.json').read_text());names=list(HS['grid']);R=json.loads((H/'report_place_settings.json').read_text())
def load(p):
    if not p.exists():p=Path(str(p)+'.gz')
    op=gzip.open if p.suffix=='.gz' else open
    with op(p,'rt') as f:return list(csv.DictReader(f)) if '.csv' in p.name else json.load(f)
def write(p,rs):
    if not rs:return
    with p.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
def dec(x):
    with localcontext() as c:c.prec=80;return str(D(x.numerator)/D(x.denominator))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(load(H/'runs'/'F0'/'bundle_exact_gate_E5.json').values())
summ=[];annual=[];all_bodies=[];tops=[];first=[];empty=[];sponsors=[];ledgers={};ledger_totals=[]
baseline_empty=None
for n in names:
    d=H/'runs'/n
    ident=load(d/'input_identity.json')
    assert ident['habitat_factors_sha256']==sha(H/'habitat_factors.json')
    assert ident['habitat_source_sha256']==sha(H/'habitat.py') and ident['habitat_settings_sha256']==sha(H/'habitat_settings.json')
    assert ident['local_source_sha256']==sha(H/'local_demand.py')
    checks=load(d/'bundle_checks.json');assert checks['population_nonzero']==checks['missing_decisions']==0 and checks['global_money_zero']
    sy=load(d/'bundle_yearly.csv');annual+=sy
    z=load(d/'bundle_summary.csv')[0];z['peak_rss_kib']=max(int(load(d/'summary.json')['peak_rss_kib']),max(int(x['peak_rss_kib']) for x in load(d/'progress_yearly.csv')))
    market=load(d/'market_checks.json'); fam=max(market['families'],key=lambda r:F(r['max_price']));z['max_price_model_currency']=fam['max_price'];z['max_price_family']=fam['family']
    for k,v in HS['grid'][n].items():z[k]=v
    z['FREIGHT']=True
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
totals={r['run']:F(r['residents_2226']) for r in summ}
base=totals['F0'];best=max(summ,key=lambda r:F(r['residents_2226']))['run']
labels=['E5 exact control','CR','VF','CR + VF','CR + VF, j0=300 p=0.10','CR + VF, rho=1000']
attrib=[dict(run=r['run'],switch=labels[i],residents=r['residents_2226'],added=dec(F(r['residents_2226'])-base),bodies=r['bodies_2226']) for i,r in enumerate(summ)]
effects=[dict(effect=label,from_run=a,to_run=b,residents_added=dec(totals[b]-totals[a])) for label,a,b in [('CR','F0','F1'),('VF','F0','F2'),('CR + VF','F0','F3'),('larger j0 and p jointly','F3','F4'),('rho=1000','F3','F5')]]
interaction=totals['F3']-totals['F1']-totals['F2']+base
effects.append(dict(effect='CR x VF interaction',from_run='factorial',to_run='F3',residents_added=dec(interaction)))
write(H/'conditional_effects.csv',effects)
for name,rows in [('growth_summary.csv',summ),('growth_yearly.csv',annual),('growth_attribution.csv',attrib),('selected_bodies_yearly.csv',all_bodies),('largest_bodies.csv',tops),('first_settled.csv',first),('empty_bodies.csv',empty),('sponsor_summary.csv',sponsors),('attribution_ledger_totals.csv',ledger_totals)]:write(H/name,rows)
with gzip.open(H/'attribution_ledger.csv.gz','wt',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(ledgers[names[0]][0]));w.writeheader()
    for n in names:w.writerows(ledgers[n])
lines=['# Size-aware programs — EXPERIMENTAL NONCANON','','All authored values PLACEHOLDER; inherited C4 settings remain on. F0 is the exact committed E5 control.','', '|Run|Switch|2226 residents|Added on F0|Bodies|','|---|---|---:|---:|---:|']
for r in attrib:lines.append('|'+ '|'.join([r['run'],r['switch'],str(round(F(r['residents']))) if r['residents'] else '',str(round(F(r['added']))),str(r['bodies'])])+'|')
lines+=['','## Conditional effects at base 1000','','|Effect|From|To|Residents added|','|---|---|---|---:|']
for r in effects:lines.append('|'+ '|'.join(str(round(F(r[k]))) if k=='residents_added' else str(r[k]) for k in ('effect','from_run','to_run','residents_added'))+'|')
lines+=['','CR x VF is the exact factorial interaction. F4 and F5 are conditional changes from F3. Headcounts rounded only in this report; raw data retains exact decimals.']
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
for n in names:
    by=defaultdict(F)
    for r in ledgers[n]:
        b=r['body'];y=r['year'];v=F(r['residents'])
        for typ,k in [('class',classes[b]),('region',rung['rungs'][rung['body_rung'][b]])]:by[y,typ,k]+=v
    classes_rows.extend(dict(run=n,year=y,group=typ,name=k,residents=dec(v)) for (y,typ,k),v in sorted(by.items()))
for n in names:
    final=sorted((r for r in ledgers[n] if int(r['year'])==C['clock']['end_year']),key=lambda r:(-F(r['residents']),r['body']))
    for i,r in enumerate(final[:R['canon_count']],1):
        b=r['body'];canon_rows.append(dict(run=n,rank=i,body=b,residents=r['residents'],canon_population=canon.get(b,''),canon_rank=rank.get(b,''),label='COMPARISON ONLY, NOT USED'))
write(H/'population_class_region.csv',classes_rows);write(H/'canon_top15.csv',canon_rows);write(H/'canon_reference_top15.csv',[dict(canon_rank=rank[b],body=b,canon_population=canon[b]) for b in sorted(rank,key=rank.get)[:R['canon_count']]]);write(H/'chart_ready.csv',chart)
for n in dict.fromkeys(('F0',best)):
    d=H/'runs'/n;out=H/'explorer'/n;out.mkdir(parents=True,exist_ok=True)
    legacy=H.parent/'explorer_data_kt_20261228'
    write(out/'body_catalog.csv',catalog)
    programs=load(d/'settlement_programs.json');program_years=load(d/'program_years.json');program_jobs={(r['body'],int(r['year'])):F(r['jobs']) for r in program_years};program_starts=Counter(int(r['first_year']) for r in programs)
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
        outrows.append(dict(body_id=b,year=y,status=label,residents=r['residents'],base_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],paid_local_jobs=r['local_jobs'],births=r['births'],deaths=r['deaths'],departures=r['departures'],commissioned_sites_to_date=len(ss),sites_operating=len(active),local_capacity_projects_to_date=len(lp),orbital_nodes=orbital,sales_that_year=sales,distinct_owners=len(owners),surface_status=status(ss),orbital_status=status(orbital),institutions_status=status(F(l['institutional_jobs'])+program_jobs.get((b,y),F())),populations_status=status(p),flows_status=status(sales),local_capacity_status=status(installed)))
    assert len(outrows)==90*201
    with (legacy/'body_year.csv').open() as f:header=next(csv.reader(f))
    assert list(outrows[0])==header
    write(out/'body_year.csv',outrows)
    local_year={int(r['year']):r for r in load(d/'local_yearly.csv')}; owner_year={int(r['year']):r for r in load(d/'owner_yearly.csv')}
    write(out/'yearly_totals.csv',[dict(year=x['year'],residents=x['residents'],outposts=sum(r['status']=='OUTPOST' for r in outrows if r['year']==int(x['year'])),settlements=sum(r['status']=='SETTLEMENT' for r in outrows if r['year']==int(x['year'])),sites_operating=sum(r['sites_operating'] for r in outrows if r['year']==int(x['year'])),projects_started=int(F(local_year[int(x['year'])]['projects_started']))+program_starts[int(x['year'])],sales=sum(r['sales_that_year'] for r in outrows if r['year']==int(x['year'])),idle_mine_balance=owner_year[int(x['year'])]['stranded_balance']) for x in annual if x['run']==n])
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
    for x in programs:
        last_paid=max(int(y['year']) for y in program_years if y['body']==x['body'] and F(y['jobs'])>0)
        stopped='' if last_paid==C['clock']['end_year'] else last_paid
        projectrows.append(dict(project_id=x['project_id'],body_id=x['body'],kind='SETTLEMENT_PROGRAM',family='',need='',owner=x['sponsor'],operator=x['sponsor'],start_year=x['first_year'],year_commissioned=x['first_year'],funding_source='sponsor program',decision_reference=x['decision_reference'],study_reference=x['study_reference'],funding_decision_reference=x['funding_transaction'],parent_project='',stopped_operating_year=stopped))
    assert len({r['project_id'] for r in projectrows})==len(projectrows) and all(r['decision_reference'] for r in projectrows)
    with (legacy/'projects.csv').open() as f:assert list(projectrows[0])==next(csv.reader(f))
    write(out/'projects.csv',sorted(projectrows,key=lambda r:r['project_id']))
    with (out/'README.md').open('a') as f:f.write('Orbit is the existing semimajor axis in AU (source navigation grade may be zero); radius is km; mass derived from GM/G in kg. Unmatched or missing data left blank. Stop year is last active year, not formal closure. Mining funding labels use recorded decisions.\n')
# Independent habitat and settlement-program audit using only retained public records.
factors=load(H/'habitat_factors.json');assert set(factors)==set(classes)
write(H/'housing_cost_by_body.csv',list(factors.values()))
defaults={field:sum(r[field+'_source'].startswith('CLASS_DEFAULT') for r in factors.values()) for field in ('g','R','Text','pext','phab','radius')}
(H/'default_field_counts.json').write_text(json.dumps(defaults,indent=2)+'\n')
programs_all=[];program_years_all=[];no_family=[];no_family_years=[];housing_audit=[];lapses=[]
q=D(1).scaleb(-load(H/'settings.json')['flow_decimal_places'])
from decimal import ROUND_HALF_EVEN
factor_q=D(1).scaleb(-HS['factor_decimal_places'])
def crowd(n,b,pop):
    if not HS['grid'][n]['CR']:return D(1)
    with localcontext() as c:
        c.prec=80
        return (1+D(str(pop))/(D(HS['grid'][n]['rho'])*D(factors[b]['area_km2']))).quantize(factor_q)
def applied_cost(n,b,pop):
    base=D(factors[b]['C_b'])
    if not HS['grid'][n]['CR']:return base
    with localcontext() as c:
        c.prec=80
        return (base*crowd(n,b,pop)).quantize(factor_q)
def hcapacity(money,b,n,pop=0):
    v=F(money)*F(HS['grid'][n]['housing_base'])/F(applied_cost(n,b,pop))
    with localcontext() as c:
        c.prec=80
        return F((D(v.numerator)/D(v.denominator)).quantize(q))
for n in names:
    d=H/'runs'/n;inv=load(d/'inventory.json');p=load(d/'settlement_programs.json');ys=load(d/'program_years.json');spec=HS['grid'][n]
    assert len({r['body'] for r in p})==len(p)
    if not spec['NM']:assert not p and not ys
    views={r['observation_id']:r for r in inv['study_family_findings']}
    nofam={r['body'] for r in views.values() if not r['families_found']}
    found={r['body'] for r in views.values() if r['families_found']}
    nofam-=found
    prog_by={r['body']:r for r in p}
    wage=F(load(H/'engine_settings.json')['wage_per_job'])
    currency=F(C['local_demand']['currency_quantum']['value'])
    tx=set();decisions=set();program_housing=defaultdict(F);progyr={}
    bodyyear={(r['body'],int(r['year'])):r for r in load(d/'local_body_year.csv')}
    ledger_by={(r['body'],int(r['year'])):r for r in ledgers[n]}
    for r in ys:
        v=views[r['study_reference']]
        assert v['body']==r['body'] and v['sponsor']==r['sponsor'] and (spec['NM2'] or not v['families_found']) and v['review_result']=='SUPPORTS_ADVANCE' and v['study_receipt']==r['study_receipt']
        envelope=F(r['envelope']);paid=F(r['wages']);capex=F(r['housing_spending'])
        assert envelope==((F(r['funds'])*F(spec['p']))//currency)*currency
        if spec['NM2'] and not r['existing']:
            ratio=F(load(H/'settings.json')['values']['founding_residents_per_base_job']) * F(applied_cost(n,r['body'],ledger_by[r['body'],r['year']]['opening_residents'])) / F(spec['housing_base']) / wage
            units=min(int(F(spec['j0'])*wage/currency),int((F(r['budget_before'])/currency)/(1+ratio)))
            assert paid==units*currency and F(r['housing_reserved'])==-(-units*ratio.numerator//ratio.denominator)*currency and capex>=F(r['housing_reserved'])
        else:assert paid==min(F(r['budget_before']) if spec['NM2'] else envelope,F(spec['j0'])*wage)
        assert F(r['jobs'])*wage==paid and paid+capex<=envelope
        assert bool(paid)==bool(r['wage_transaction'])==bool(r['decision_reference'])
        if paid:
            assert r['wage_transaction'] not in tx and r['decision_reference'] not in decisions
            tx.add(r['wage_transaction']);decisions.add(r['decision_reference'])
            assert F(bodyyear[r['body'],r['year']]['site_wages'])>=paid
        if r['outcome']=='STARTED':
            assert (spec['NM2'] or capex==envelope-paid) and prog_by[r['body']]['first_year']==r['year']
        else:assert capex==0
        assert bool(capex)==bool(r['housing_transaction'])
        if capex:
            assert r['housing_transaction'] not in tx;tx.add(r['housing_transaction'])
        assert F(r['housing_added'])==hcapacity(capex,r['body'],n,ledger_by[r['body'],r['year']]['opening_residents'])
        program_housing[r['body'],r['year']]+=F(r['housing_added'])
        assert (r['body'],r['year']) not in progyr
        progyr[r['body'],r['year']]=r
        program_years_all.append(dict(run=n,**r))
    for r in p:
        assert r['body'] in prog_by and r['decision_reference'] in decisions and r['funding_transaction'] in tx
        yrrows=[progyr[r['body'],y] for y in range(int(r['first_year']),C['clock']['end_year']+1)]
        last_paid=max(x['year'] for x in yrrows if F(x['jobs'])>0)
        lapse_years=[x['year'] for x in yrrows if F(x['jobs'])==0]
        def lapse_reason(x):return 'NO_PROGRAM_ENVELOPE' if not F(x['envelope']) else 'EARLIER_PROGRAM_PAYROLL_EXHAUSTED_ENVELOPE' if not F(x['budget_before']) else 'INSUFFICIENT_REMAINDER'
        for x in yrrows:
            if F(x['jobs'])==0:
                lapses.append(dict(run=n,body=r['body'],sponsor=r['sponsor'],year=x['year'],budget_before=x['budget_before'],envelope=x['envelope'],reason=lapse_reason(x),prior_program_spending=dec(F(x['envelope'])-F(x['budget_before']))))
        programs_all.append(dict(run=n,**r,last_year_paid=last_paid,final_status='PAID' if last_paid==C['clock']['end_year'] else 'LAPSED',lapsed_year_count=len(lapse_years),reason_final=lapse_reason(yrrows[-1]) if last_paid<C['clock']['end_year'] else '',final_envelope=yrrows[-1]['envelope'],final_budget_before=yrrows[-1]['budget_before'],jobs_first_year=progyr[(r['body'],int(r['first_year']))]['jobs'],jobs_2226=progyr.get((r['body'],C['clock']['end_year']),{}).get('jobs','0'),residents_2226=bodyyear[r['body'],C['clock']['end_year']]['residents']))
    for b in sorted(nofam):
        pr=prog_by.get(b,{});last=progyr.get((b,C['clock']['end_year']),{})
        final=bodyyear[b,C['clock']['end_year']]
        no_family.append(dict(run=n,body=b,first_program_year=pr.get('first_year',''),sponsor=pr.get('sponsor',''),jobs_2226=last.get('jobs','0'),total_jobs_2226=ledger_by[b,C['clock']['end_year']]['jobs'],residents_2226=final['residents'],housing_2226=final['housing_capacity'],applied_C_b=str(applied_cost(n,b,ledger_by[b,C['clock']['end_year']]['opening_residents'])),**{k:factors[b][k] for k in ('G','R','T','P','C_b','defaults')}))
        for y in range(C['clock']['start_year'],C['clock']['end_year']+1):
            r=bodyyear[b,y];pr=progyr.get((b,y),{})
            no_family_years.append(dict(run=n,year=y,body=b,program_jobs=pr.get('jobs','0'),program_wages=pr.get('wages','0'),total_jobs=ledger_by[b,y]['jobs'],local_jobs=r['local_jobs'],service_jobs=r['inherited_service_jobs'],institutional_jobs=ledger_by[b,y]['institutional_jobs'],residents=r['residents'],housing=r['housing_capacity'],founders=r['founders'],program_outcome=pr.get('outcome','')))
    report=load(next(d.glob('*_report.json*')));added=defaultdict(F)
    for site in report['non_ceres_chain']:
        commissioned=[r for r in site['physical'] if r['stage']=='COMMISSIONED']
        if not commissioned:continue
        assert len(commissioned)==1;y=commissioned[0]['year']
        construction=sum((F(r['amount']) for r in site['physical'] if r['stage']=='CONSTRUCTION' and r['year']<=y),F())
        added[site['body'],y]+=hcapacity(construction,site['body'],n,ledger_by[site['body'],y]['opening_residents'])
    grow={(r['body'],int(r['year'])):F(r['requested_capacity']) if F(r['paid']) else F() for r in load(d/'housing_growth.csv')}
    prior=defaultdict(F)
    for r in ledgers[n]:
        b=r['body'];y=int(r['year']);opening=prior[b];physical=added[b,y];program=program_housing[b,y];extra=grow.get((b,y),F());closing=F(r['housing'])
        assert opening+physical+program+extra==closing,(n,b,y,opening,physical,program,extra,closing)
        prior[b]=closing
        housing_audit.append(dict(run=n,body=b,year=y,opening=dec(opening),physical_project_capacity=dec(physical),program_capacity=dec(program),housing_growth=dec(extra),closing=dec(closing),residual='0'))
    checks=load(d/'bundle_checks.json')
    assert checks['population_nonzero']==checks['missing_decisions']==0 and checks['global_money_zero']
write(H/'programs_funded.csv',programs_all);write(H/'program_lapses.csv',lapses);write(H/'program_years.csv',program_years_all);write(H/'no_family_bodies.csv',no_family);write(H/'no_family_yearly.csv',no_family_years)
write(H/'housing_audit.csv',housing_audit)
lines+=['','## No-family bodies and programs','','|Run|Body|Sponsor|First program year|2226 paid program jobs|2226 total jobs|2226 residents|Housing|Applied C_b|','|---|---|---|---:|---:|---:|---:|---:|---:|']
for r in no_family:lines.append('|'+ '|'.join(str(round(F(r[k]))) if k in ('jobs_2226','total_jobs_2226','residents_2226','housing_2226') else str(r[k]) for k in ('run','body','sponsor','first_program_year','jobs_2226','total_jobs_2226','residents_2226','housing_2226','applied_C_b'))+'|')
lines+=['','|No-family body|G|R|T|P|Full C_b|','|---|---:|---:|---:|---:|---:|']
for b in sorted({r['body'] for r in no_family}):
    lines.append('|'+ '|'.join([b]+[factors[b][k] for k in ('G','R','T','P','C_b')])+'|')
lines+=['','|Run|Programs established|Paid in final year|Lapsed in final year|','|---|---:|---:|---:|']
for n in names:
    rs=[r for r in programs_all if r['run']==n]
    lines.append(f"|{n}|{len(rs)}|{sum(r['final_status']=='PAID' for r in rs)}|{sum(r['final_status']=='LAPSED' for r in rs)}|")
lines+=['','Size basis: '+HS['size_basis'],'','NM2 basis: '+HS['NM2_basis'],'','Program basis: '+HS['program_basis'],'','Housing factors: '+HS['factor_basis'],'','|Field|Defaulted bodies|','|---|---:|']
for k,v in defaults.items():lines.append(f'|{k}|{v}|')
lines+=['','## 2226 population by class and region','','|Group|Name|'+'|'.join(names)+'|','|---|---|'+'|'.join(['---:']*len(names))+'|']
cr={(r['run'],r['group'],r['name']):r['residents'] for r in classes_rows if int(r['year'])==C['clock']['end_year']}
for group,k in sorted({(r['group'],r['name']) for r in classes_rows}):
    lines.append('|'+ '|'.join([group,k]+[str(round(F(cr[n,group,k]))) for n in names])+'|')
lines+=['','## Top-15 canon overlap (comparison only)','','|Run|Overlap out of 15|','|---|---:|']
for n in names:
    lines.append(f"|{n}|{sum(r['run']==n and bool(r['canon_rank']) and int(r['canon_rank'])<=R['canon_count'] for r in canon_rows)}|")
lines+=['','## Rank comparison: F3–F5 and canon','','|Rank|Canon|F3|F4|F5|','|---:|---|---|---|---|']
for i in range(1,R['canon_count']+1):
    cb=next(b for b in rank if rank[b]==i)
    text=[str(i),cb+' ('+str(round(F(canon[cb])))+')']
    for n in ('F3','F4','F5'):
        r=next(x for x in canon_rows if x['run']==n and x['rank']==i)
        text.append(r['body']+' ('+str(round(F(r['residents'])))+')')
    lines.append('|'+ '|'.join(text)+'|')
lines+=['','## Top 15 for highest-population run','','|Rank|Body|Residents|Canon rank|Canon residents|','|---:|---|---:|---:|---:|']
for r in canon_rows:
    if r['run']==best:lines.append('|'+ '|'.join(str(round(F(r[k]))) if k in ('residents','canon_population') and r[k] else str(r[k]) for k in ('rank','body','residents','canon_rank','canon_population'))+'|')
lines+=['','## Highest population run: '+best,'','Explorer files: F0 and '+best+'.','', '## Controls','', 'Exact F0 comparison against committed E5, 8,798 Ceres transactions and 290 events, per-body and global money, population, program provenance and independent housing audit.']
for n in ('S0_A0','S0_C'):
    k=load(H/'runs'/n/'bundle_checks.json')
    prior=H.parent/'programs_kt_20261229'/'runs'/n
    assert load(H/'runs'/n/'bundle_strict_money_failures.csv')==load(prior/'bundle_strict_money_failures.csv'),(n,'changed S0 exact residuals')
    lines.append(f"- {n}: step 4 comparison PASS; global exact money {'PASS' if k['global_money_zero'] else 'FAIL - inherited'}; {k['nonzero_kernel_callbacks']} nonzero callbacks; residual {k['kernel_net']}.")
killed=[n for n in (*names,'S0_A0','S0_C') if 'WORKER exit 137' in (H/(n+'.log')).read_text() or any('Killed' in l for l in (H/(n+'.log')).read_text().splitlines() if not l.startswith('{'))]
lines+=['', 'Killed runs: '+(', '.join(killed) if killed else 'none')+'.', 'Full public records, per-body housing factors, yearly population by class/region, program decisions and chart-ready body-years retained. Program jobs are included in paid base-job totals, not mining output. The legacy arrival_mine attribution column includes program base jobs; the union breakdown subtracts program jobs explicitly.']
# Compare union of canon and both model top-15 lists, selected strictly from data.
import physical_place as pp
pp.QUOTES=load(H/'propulsion_quotes.json')
union=set(sorted(rank,key=rank.get)[:R['canon_count']])|{r['body'] for r in canon_rows if r['run'] in ('F0','F4')}
breakdown=[]
for n in ('F0','F4'):
    d=H/'runs'/n;y=C['clock']['end_year'];flows=defaultdict(lambda:[F(),F()]);
    for x in ledgers[n]:flows[x['body']][0]+=F(x['arrivals']);flows[x['body']][1]+=F(x['departures'])
    program={(r['body'],int(r['year'])):F(r['jobs']) for r in load(d/'program_years.json')};life=load(d/'site_lifecycle.json')
    for r in ledgers[n]:
        b=r['body']
        if int(r['year'])!=y or b not in union:continue
        pj=program.get((b,y),F());mines=[x for x in life if x['body']==b and x['commission_year'] is not None and x['commission_year']<=y]
        active=sum(bool(x['operating_in_final_year']) for x in mines);depleted=sum(bool(x['exhausted']) and not x['operating_in_final_year'] for x in mines);idle=len(mines)-active-depleted
        breakdown.append(dict(run=n,body=b,canon_rank=rank.get(b,''),model_rank=next((x['rank'] for x in canon_rows if x['run']==n and x['body']==b),''),mining_jobs=dec(F(r['site_jobs'])-pj),program_jobs=dec(pj),institutional_jobs=r['institutional_jobs'],paid_local_jobs=r['local_jobs'],service_jobs=r['service_jobs'],housing_capacity=r['housing'],residents=r['residents'],arrivals=r['arrivals'],departures=r['departures'],arrivals_2026_2226=dec(flows[b][0]),departures_2026_2226=dec(flows[b][1]),pull_factor=str(pp.pull(b,y)) if b in pp.QUOTES[str(y)] else '',radius_km=factors[b]['radius_km'],radius_source=factors[b]['radius_source'],area_km2=factors[b]['area_km2'],density=dec(F(r['residents'])/F(factors[b]['area_km2'])),opening_density=dec(F(r['opening_residents'])/F(factors[b]['area_km2'])),crowding_multiplier=str(crowd(n,b,r['opening_residents'])),C_b=factors[b]['C_b'],housing_cost=str(applied_cost(n,b,r['opening_residents'])),active_mines=active,idle_mines=idle,depleted_mines=depleted))
write(H/'top15_union_breakdown.csv',breakdown)
# Reconcile shared sponsor envelope and selection ranking from all retained decisions,
# including rejected candidates, not merely funded program rows.
budget_audit=[]
for n in names:
    spec=HS['grid'][n];d=H/'runs'/n
    currency=F(C['local_demand']['currency_quantum']['value']);due=F(spec['j0'])*F(load(H/'engine_settings.json')['wage_per_job'])
    views={r['observation_id']:r for r in load(d/'inventory.json')['study_family_findings']}
    programs={r['body']:r for r in load(d/'settlement_programs.json')}
    pops={(r['body'],int(r['year'])):r['opening_residents'] for r in ledgers[n]}
    for y in range(C['clock']['start_year'],C['clock']['end_year']+1):
        sponsor_rows=load(d/'decision_years'/f'{y}_sponsor.json')
        body_rows=load(d/'decision_years'/f'{y}_body.json')
        expected={(b['body'],views[ref]['sponsor'],ref) for b in body_rows for ref in b['study_references'] if views[ref]['review_result']=='SUPPORTS_ADVANCE' and (b['body'] not in programs or int(programs[b['body']]['first_year'])>=y)}
        actual={(r['body'],r['sponsor'],r['study_reference']) for sp in sponsor_rows for r in sp.get('program_decisions',[]) if not r['existing']}
        assert expected==actual,(n,y,'missing/extra NM2 candidates',expected-actual,actual-expected)
        for sp in sponsor_rows:
            rows=sp.get('program_decisions',[])
            if not rows:continue
            opening=F(rows[0]['envelope']);left=opening
            scores=[];seen_new=False
            for r in rows:
                v=views[r['study_reference']]
                assert v['body']==r['body'] and v['sponsor']==r['sponsor'] and v['review_result']=='SUPPORTS_ADVANCE' and v['study_receipt']==r['study_receipt']
                assert F(r['envelope'])==opening and F(r['budget_before'])==left
                if not r['existing']:
                    seen_new=True
                    if r['rank_score']:
                        scores.append(F(factors[r['body']]['radius_km'])/(F(r['quote_usd'])*F(r['housing_cost'])) if spec['VF'] else F(r['quote_usd'])*F(r['housing_cost'])/F(spec['j0']))
                        assert F(r['quote_usd'])==F(pp.QUOTES[str(y)][r['body']]['price_usd']) and F(r['housing_cost'])==F(applied_cost(n,r['body'],pops[r['body'],y]))
                else:assert not seen_new
                pay=F(r['wages'])
                reserved=F(r['housing_reserved'])
                if r['outcome'] in ('ALREADY_PROGRAMMED','NO_QUOTE'):assert pay==reserved==0
                elif r['existing']:assert pay==min(due,left) and reserved==0
                else:
                    w=F(load(H/'engine_settings.json')['wage_per_job'])
                    ratio=F(load(H/'settings.json')['values']['founding_residents_per_base_job'])*F(applied_cost(n,r['body'],pops[r['body'],y]))/F(spec['housing_base'])/w
                    units=min(int(due/currency),int((left/currency)/(1+ratio)))
                    assert pay==units*currency and reserved==-(-units*ratio.numerator//ratio.denominator)*currency
                left-=pay+reserved
            assert scores==sorted(scores,reverse=spec['VF'])
            capex=sum((F(r['housing_spending']) for r in rows),F());left-=capex-sum((F(r['housing_reserved']) for r in rows),F())
            assert left>=0 and all(F(r['budget_closing'])==left for r in rows)
            budget_audit.append(dict(run=n,year=y,sponsor=sp['sponsor'],opening_envelope=dec(opening),wages=dec(sum((F(r['wages']) for r in rows),F())),housing=dec(capex),closing=dec(left),residual='0',candidates=len(rows),starts=sum(r['outcome']=='STARTED' for r in rows)))
write(H/'program_budget_audit.csv',budget_audit)
assert all(r['residual']=='0' for r in budget_audit)
write(H/'no_family_F0_F4_yearly.csv',[r for r in no_family_years if r['run'] in names[:5]])
lines+=['','Detailed union breakdown: top15_union_breakdown.csv (end-year density and opening-year density, applied crowding multiplier and housing cost; no assumed habitable-surface fraction). Program status and last paid year: programs_funded.csv; each unpaid year and budget-order reason: program_lapses.csv. Annual no-family population (including Venus): no_family_F0_F4_yearly.csv. Shared sponsor budget and ranking audit: program_budget_audit.csv.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
shutil.copyfile(H/'sizeaware-supervisor.log',H/'supervisor_history.log')
print('REPORT_COMPLETE',best,defaults,flush=True)
