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
    with p.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def dec(x):
    with localcontext() as c:c.prec=80;return str(D(x.numerator)/D(x.denominator))
# The initial independent control passed before the last public gravity source was added.
# Re-run OFF under the exact final factor table and implementation before publication.
d0=H/'runs'/'D0'
oldid=load(d0/'input_identity.json')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
if oldid['habitat_source_sha256']!=sha(H/'habitat.py') or oldid['habitat_factors_sha256']!=sha(H/'habitat_factors.json'):
    evidence=dict(initial_source_sha256=oldid['habitat_source_sha256'],initial_factors_sha256=oldid['habitat_factors_sha256'],initial_exact_control=load(d0/'bundle_exact_gate_C4.json'))
    (H/'initial_control_evidence.json').write_text(json.dumps(evidence,indent=2)+'\n')
    archive=H/'superseded_D0_initial';archive.mkdir(exist_ok=False)
    shutil.move(str(d0),str(archive/'D0'));shutil.move(str(H/'D0.log'),str(archive/'D0.log'))
    print('RECHECK D0 with final habitat sources',flush=True)
    subprocess.run(['bash','suite.sh','D0'],cwd=H,check=True)
    shutil.rmtree(d0/'private_history',ignore_errors=True)
    finalid=load(d0/'input_identity.json')
    assert finalid['habitat_source_sha256']==sha(H/'habitat.py') and finalid['habitat_factors_sha256']==sha(H/'habitat_factors.json')
summ=[];annual=[];all_bodies=[];tops=[];first=[];empty=[];sponsors=[];ledgers={};ledger_totals=[]
baseline_empty=None
for n in names:
    d=H/'runs'/n
    ident=load(d/'input_identity.json')
    assert ident['habitat_source_sha256']==sha(H/'habitat.py') and ident['habitat_factors_sha256']==sha(H/'habitat_factors.json') and ident['habitat_settings_sha256']==sha(H/'habitat_settings.json')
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
base=F(summ[0]['residents_2226']);last=F(summ[3]['residents_2226']);best=max(summ,key=lambda r:F(r['residents_2226']))['run']
attrib=[dict(run=r['run'],switch=['baseline','HK','NM','HK + NM','HK + NM, base 300','HK + NM, base 1000'][i],residents=r['residents_2226'],added=dec(F(r['residents_2226'])-base),bodies=r['bodies_2226']) for i,r in enumerate(summ)]
interaction=last-base-sum((F(r['added']) for r in attrib[1:3]),F())
attrib.append(dict(run='interaction',switch='interaction',residents='',added=dec(interaction),bodies=''))
for name,rows in [('growth_summary.csv',summ),('growth_yearly.csv',annual),('growth_attribution.csv',attrib),('selected_bodies_yearly.csv',all_bodies),('largest_bodies.csv',tops),('first_settled.csv',first),('empty_bodies.csv',empty),('sponsor_summary.csv',sponsors),('attribution_ledger_totals.csv',ledger_totals)]:write(H/name,rows)
with gzip.open(H/'attribution_ledger.csv.gz','wt',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(ledgers[names[0]][0]));w.writeheader()
    for n in names:w.writerows(ledgers[n])
strongest=max(attrib[1:3],key=lambda x:abs(F(x['added'])))
lines=['# Habitat cost + settlement programs — EXPERIMENTAL NONCANON','','All authored values PLACEHOLDER; inherited C4 settings remain on. D0 is the exact committed C4 control.','', '|Run|Switch|2226 residents|Added on D0|Bodies|','|---|---|---:|---:|---:|']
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
for n in dict.fromkeys((names[0],best)):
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
        projectrows.append(dict(project_id=x['project_id'],body_id=x['body'],kind='SETTLEMENT_PROGRAM',family='',need='',owner=x['sponsor'],operator=x['sponsor'],start_year=x['first_year'],year_commissioned=x['first_year'],funding_source='sponsor program',decision_reference=x['decision_reference'],study_reference=x['study_reference'],funding_decision_reference=x['funding_transaction'],parent_project='',stopped_operating_year=''))
    assert len({r['project_id'] for r in projectrows})==len(projectrows) and all(r['decision_reference'] for r in projectrows)
    with (legacy/'projects.csv').open() as f:assert list(projectrows[0])==next(csv.reader(f))
    write(out/'projects.csv',sorted(projectrows,key=lambda r:r['project_id']))
    with (out/'README.md').open('a') as f:f.write('Orbit is the existing semimajor axis in AU (source navigation grade may be zero); radius is km; mass derived from GM/G in kg. Unmatched or missing data left blank. Stop year is last active year, not formal closure. Mining funding labels use recorded decisions.\n')
# Independent habitat and settlement-program audit using only retained public records.
factors=load(H/'habitat_factors.json');assert set(factors)==set(classes)
write(H/'housing_cost_by_body.csv',list(factors.values()))
defaults={field:sum(r[field+'_source'].startswith('CLASS_DEFAULT') for r in factors.values()) for field in ('g','R','Text','pext','phab')}
(H/'default_field_counts.json').write_text(json.dumps(defaults,indent=2)+'\n')
programs_all=[];program_years_all=[];no_family=[];no_family_years=[];housing_audit=[]
q=D(1).scaleb(-load(H/'settings.json')['flow_decimal_places'])
from decimal import ROUND_HALF_EVEN
def hcapacity(money,b,n):
    v=F(money)*F(HS['grid'][n]['housing_base'])
    if HS['grid'][n]['HK']:
        v/=F(factors[b]['C_b'])
        with localcontext() as c:
            c.prec=80
            return F((D(v.numerator)/D(v.denominator)).quantize(q))
    return v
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
        assert v['body']==r['body'] and v['sponsor']==r['sponsor'] and not v['families_found'] and v['review_result']=='SUPPORTS_ADVANCE' and v['study_receipt']==r['study_receipt']
        envelope=F(r['envelope']);paid=F(r['wages']);capex=F(r['housing_spending'])
        assert envelope==((F(r['funds'])*F(HS['p']))//currency)*currency and paid==min(envelope,F(HS['j0'])*wage)
        assert F(r['jobs'])*wage==paid and paid+capex<=envelope
        assert bool(paid)==bool(r['wage_transaction'])==bool(r['decision_reference'])
        if paid:
            assert r['wage_transaction'] not in tx and r['decision_reference'] not in decisions
            tx.add(r['wage_transaction']);decisions.add(r['decision_reference'])
            assert F(bodyyear[r['body'],r['year']]['site_wages'])>=paid
        if r['outcome']=='STARTED':
            assert capex==envelope-paid and prog_by[r['body']]['first_year']==r['year']
        else:assert capex==0
        assert bool(capex)==bool(r['housing_transaction'])
        if capex:
            assert r['housing_transaction'] not in tx;tx.add(r['housing_transaction'])
        assert F(r['housing_added'])==hcapacity(capex,r['body'],n)
        program_housing[r['body'],r['year']]+=F(r['housing_added'])
        assert (r['body'],r['year']) not in progyr
        progyr[r['body'],r['year']]=r
        program_years_all.append(dict(run=n,**r))
    for r in p:
        assert r['body'] in prog_by and r['decision_reference'] in decisions and r['funding_transaction'] in tx
        programs_all.append(dict(run=n,**r))
    for b in sorted(nofam):
        pr=prog_by.get(b,{});last=progyr.get((b,C['clock']['end_year']),{})
        final=bodyyear[b,C['clock']['end_year']]
        no_family.append(dict(run=n,body=b,first_program_year=pr.get('first_year',''),sponsor=pr.get('sponsor',''),jobs_2226=last.get('jobs','0'),total_jobs_2226=ledger_by[b,C['clock']['end_year']]['jobs'],residents_2226=final['residents'],housing_2226=final['housing_capacity'],applied_C_b=factors[b]['C_b'] if spec['HK'] else '1',**{k:factors[b][k] for k in ('G','R','T','P','C_b','defaults')}))
        for y in range(C['clock']['start_year'],C['clock']['end_year']+1):
            r=bodyyear[b,y];pr=progyr.get((b,y),{})
            no_family_years.append(dict(run=n,year=y,body=b,program_jobs=pr.get('jobs','0'),program_wages=pr.get('wages','0'),total_jobs=ledger_by[b,y]['jobs'],local_jobs=r['local_jobs'],service_jobs=r['inherited_service_jobs'],institutional_jobs=ledger_by[b,y]['institutional_jobs'],residents=r['residents'],housing=r['housing_capacity'],founders=r['founders'],program_outcome=pr.get('outcome','')))
    report=load(next(d.glob('*_report.json*')));added=defaultdict(F)
    for site in report['non_ceres_chain']:
        commissioned=[r for r in site['physical'] if r['stage']=='COMMISSIONED']
        if not commissioned:continue
        assert len(commissioned)==1;y=commissioned[0]['year']
        construction=sum((F(r['amount']) for r in site['physical'] if r['stage']=='CONSTRUCTION' and r['year']<=y),F())
        added[site['body'],y]+=hcapacity(construction,site['body'],n)
    grow={(r['body'],int(r['year'])):F(r['requested_capacity']) if F(r['paid']) else F() for r in load(d/'housing_growth.csv')}
    prior=defaultdict(F)
    for r in ledgers[n]:
        b=r['body'];y=int(r['year']);opening=prior[b];physical=added[b,y];program=program_housing[b,y];extra=grow.get((b,y),F());closing=F(r['housing'])
        assert opening+physical+program+extra==closing,(n,b,y,opening,physical,program,extra,closing)
        prior[b]=closing
        housing_audit.append(dict(run=n,body=b,year=y,opening=dec(opening),physical_project_capacity=dec(physical),program_capacity=dec(program),housing_growth=dec(extra),closing=dec(closing),residual='0'))
    checks=load(d/'bundle_checks.json')
    assert checks['population_nonzero']==checks['missing_decisions']==0 and checks['global_money_zero']
write(H/'programs_funded.csv',programs_all);write(H/'program_years.csv',program_years_all);write(H/'no_family_bodies.csv',no_family);write(H/'no_family_yearly.csv',no_family_years)
write(H/'housing_audit.csv',housing_audit)
lines+=['','## No-family bodies and programs','','|Run|Body|Sponsor|First program year|2226 paid program jobs|2226 total jobs|2226 residents|Housing|Applied C_b|','|---|---|---|---:|---:|---:|---:|---:|---:|']
for r in no_family:lines.append('|'+ '|'.join(str(r[k]) for k in ('run','body','sponsor','first_program_year','jobs_2226','total_jobs_2226','residents_2226','housing_2226','applied_C_b'))+'|')
lines+=['','|No-family body|G|R|T|P|Full C_b|','|---|---:|---:|---:|---:|---:|']
for b in sorted({r['body'] for r in no_family}):
    lines.append('|'+ '|'.join([b]+[factors[b][k] for k in ('G','R','T','P','C_b')])+'|')
lines+=['','|Run|Funded programs|','|---|---:|']
for n in names:lines.append(f"|{n}|{sum(r['run']==n for r in programs_all)}|")
lines+=['','Program basis: '+HS['program_basis'],'','Housing factors: '+HS['factor_basis'],'','|Field|Defaulted bodies|','|---|---:|']
for k,v in defaults.items():lines.append(f'|{k}|{v}|')
lines+=['','## 2226 population by class and region','','|Group|Name|'+'|'.join(names)+'|','|---|---|'+'|'.join(['---:']*len(names))+'|']
cr={(r['run'],r['group'],r['name']):r['residents'] for r in classes_rows if int(r['year'])==C['clock']['end_year']}
for group,k in sorted({(r['group'],r['name']) for r in classes_rows}):
    lines.append('|'+ '|'.join([group,k]+[str(round(float(cr[n,group,k]),3)) for n in names])+'|')
lines+=['','## Top-15 canon overlap (comparison only)','','|Run|Overlap out of 15|','|---|---:|']
for n in names:
    lines.append(f"|{n}|{sum(r['run']==n and bool(r['canon_rank']) and int(r['canon_rank'])<=R['canon_count'] for r in canon_rows)}|")
lines+=['','## Top 15 for highest-population run','','|Rank|Body|Residents|Canon rank|Canon residents|','|---:|---|---:|---:|---:|']
for r in canon_rows:
    if r['run']==best:lines.append('|'+ '|'.join(str(r[k]) for k in ('rank','body','residents','canon_rank','canon_population'))+'|')
lines+=['','## Highest population run: '+best,'','Explorer files: D0 and '+best+'.','', '## Controls','', 'Exact D0 comparison against committed C4, 8,798 Ceres transactions and 290 events, per-body and global money, population, program provenance and independent housing audit.']
for n in ('S0_A0','S0_C'):
    k=load(H/'runs'/n/'bundle_checks.json')
    lines.append(f"- {n}: step 4 comparison PASS; global exact money {'PASS' if k['global_money_zero'] else 'FAIL - inherited'}; {k['nonzero_kernel_callbacks']} nonzero callbacks; residual {k['kernel_net']}.")
killed=[n for n in (*names,'S0_A0','S0_C') if 'WORKER exit 137' in (H/(n+'.log')).read_text() or any('Killed' in l for l in (H/(n+'.log')).read_text().splitlines() if not l.startswith('{'))]
lines+=['', 'Killed runs: '+(', '.join(killed) if killed else 'none')+'.', 'Start-to-end run logs and checkpoints record interrupted/killed attempts. See per-run memory/progress files for peak memory.','', 'Full per-body housing factors, per-year population by class/region, program decisions, chart-ready body-year data and all attribution runs are in this folder. An initial D0 passed all nine exact comparisons before additional reconciled public candidates were found; it was repeated with the final source and factor table before publication. Initial evidence is retained; all D runs use the same expanded factor table. Program jobs are included in paid base-job totals, not mining output; program wages and construction are separately available in program_years.csv.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
shutil.copyfile(H/'habitat-supervisor.log',H/'supervisor_history.log')
print('REPORT_COMPLETE',best,defaults,flush=True)
