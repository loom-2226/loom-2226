"""Public records only; full-clock combined demand report, no model changes."""
import csv,gzip,json,hashlib,shutil,ast,subprocess
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,localcontext,ROUND_DOWN
from collections import defaultdict,Counter
H=Path(__file__).resolve().parent
C=json.loads((H/'local_demand_settings.json').read_text());SET=json.loads((H/'demand_settings.json').read_text())
R=json.loads((H/'report_place_settings.json').read_text());years=range(C['clock']['start_year'],C['clock']['end_year']+1)
names=list(SET['grid']);legacy=H.parent/'explorer_data_kt_20261228'
def load(p):
    if not p.exists():p=Path(str(p)+'.gz')
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt') as f:return list(csv.DictReader(f)) if '.csv' in p.name else json.load(f)
def write(p,rs):
    if not rs:return
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
def dec(v):
    v=F(v)
    with localcontext() as c:c.prec=80;return str(D(v.numerator)/D(v.denominator))
# Final-source control: earlier OFF evidence remains valid, but replay
# after any enabled-branch arithmetic fixes so the published gate uses
# exactly the final copied model code and input projections.
g0=H/'runs'/'G0';identity=load(g0/'input_identity.json')
if identity['local_source_sha256']!=hashlib.sha256((H/'local_demand.py').read_bytes()).hexdigest() or identity['demand_source_sha256']!=hashlib.sha256((H/'demand.py').read_bytes()).hexdigest() or identity['checkpoint_source_sha256']!=hashlib.sha256((H/'checkpoint_gate.py').read_bytes()).hexdigest():
    backup=H/'interrupted_G0_pre_final';backup.mkdir()
    shutil.copyfile(g0/'bundle_exact_gate_F4.json',H/'G0_initial_exact.json')
    shutil.copyfile(g0/'input_identity.json',H/'G0_initial_identity.json')
    shutil.move(str(g0),str(backup/'G0'));shutil.move(str(H/'G0.log'),str(backup/'G0.log'))
    print('FINAL_SOURCE_G0_REPLAY',flush=True)
    subprocess.run(['bash','suite.sh','G0'],cwd=H,check=True)
    if (g0/'private_history').exists():shutil.rmtree(g0/'private_history')
assert all(load(H/'runs'/'G0'/'bundle_exact_gate_F4.json').values())
catalog=load(H.parent/'sizeaware_kt_20261229'/'explorer'/'F4'/'body_catalog.csv')
classes={r['body_id']:r['class'] for r in catalog};rung=load(H/'region_ladder.json');flux=load(H/'flux.json')
canon={r['body_id']:r['canon_population'] for r in load(legacy/'canon_comparison.csv')}
rank={b:i+1 for i,b in enumerate(sorted((b for b in canon if canon[b]),key=lambda b:(-F(canon[b]),b)))}
annual=[];summary=[];ledgers={};canon_rows=[];classrows=[];chart=[];entrants=[];country=[];decades=[];programs=[];lapses=[];plantrows=[];compute=[];revenue=[];purchases=[];data={};funding=[];plant_year_rows=[];purchase_audits=[]
for n in names:
    d=H/'runs'/n;spec=SET['grid'][n];L=load(d/'demand_records.json');data[n]=L
    run_flux=flux
    identity=load(d/'input_identity.json');fpath=H/'flux.json'
    assert hashlib.sha256(fpath.read_bytes()).hexdigest()==identity['demand_sources']['flux']
    check=load(d/'bundle_checks.json');assert check['global_money_zero'] and check['body_money_zero'] and check['missing_decisions']==check['population_nonzero']==0
    sy=load(d/'bundle_yearly.csv');annual+=sy
    z=load(d/'bundle_summary.csv')[0];z.update(spec,sponsor_count=len(load(d/'inventory.json')['sponsor_catalog']))
    z['peak_rss_kib']=max(int(x['peak_rss_kib']) for x in load(d/'progress_yearly.csv'))
    summary.append(z)
    led=load(d/'bundle_ledger.csv.gz');ledgers[n]=led;assert len(led)==len(classes)*len(years)
    final={r['body']:F(r['residents']) for r in led if int(r['year'])==years.stop-1}
    for i,b in enumerate(sorted(final,key=lambda b:(-final[b],b))[:R['canon_count']],1):
        canon_rows.append(dict(run=n,rank=i,body=b,residents=dec(final[b]),canon_rank=rank.get(b,''),canon_population=canon.get(b,'')))
    by=defaultdict(F)
    for r in led:
        b=r['body'];y=int(r['year']);v=F(r['residents']);region=rung['rungs'][rung['body_rung'][b]]
        chart.append(dict(run=n,year=y,body=b,residents=round(v),body_class=classes[b],region=region))
        for typ,k in [('class',classes[b]),('region',region)]:by[y,typ,k]+=v
    classrows.extend(dict(run=n,year=y,group=t,name=k,residents=dec(v)) for (y,t,k),v in sorted(by.items()))
    entries={r['sponsor']:r['year'] for r in L['entries']};entrants.extend(dict(run=n,**r) for r in L['entries'])
    roster=load(d/'inventory.json')['sponsor_catalog']
    for y in years:
        active={s for s in roster if entries.get(s,years.start)<=y}
        br=load(d/'decision_years'/f'{y}_body.json');sr=load(d/'decision_years'/f'{y}_sponsor.json');cr=load(d/'decision_years'/f'{y}_candidate.json')
        assert len(br)==len(classes)==len({r['body'] for r in br}) and {r['sponsor'] for r in sr}==active
        assert all(r['study_reference'] and r['study_receipt'] for r in cr)
    spyear=defaultdict(list)
    for r in L['country']:
        spyear[r['year']].append(r);assert -1<=F(r['pressure'])<=1 and F(r['multiplier'])>0
        country.append(dict(run=n,**r))
        if (r['year']-years.start)%10==0 or r['year']==years.stop-1:decades.append(dict(run=n,**r,residents_served=round(F(r['presence']))))
    assert all({r['sponsor'] for r in spyear[y]}=={s for s in roster if entries.get(s,years.start)<=y} for y in years)
    for p in L['plants']:
        assert p['decision_reference'] and p['study_reference'] and p['study_receipt'] and p['funding_transaction']
    plantrows.extend(dict(run=n,**r) for r in L['plants'])
    purchases.extend(dict(run=n,**r) for r in L['purchases'])
    plant_year_rows.extend(dict(run=n,**r) for r in L['plant_years'])
    comp={x['year']:x for x in L['compute_years']}
    byplant=defaultdict(list)
    for x in L['plant_years']:
        byplant[x['year']].append(x)
        assert F(x['revenue'])==F(x['sold'])*F(x['price'])
        assert F(x['revenue'])==sum(F(x[k]) for k in ('wages','owner_return','local_reinvestment','reserve'))
        assert F(x['output'])==F(spec['q'])*F(run_flux[x['body']]['S_b'])
        assert x['decision_reference'] and (not F(x['revenue']) or x['transaction'])
    for y,r in comp.items():
        for k in ('output','sold','revenue'):assert F(r[k])==sum((F(x[k]) for x in byplant[y]),F())
    # Exactly reconcile the author-defined pressure recursion and actual
    # investment boundary allocations. Entry index is a rational share.
    prior={}
    for y in years:
        rs=spyear[y];total=sum((F(r['presence']) for r in rs),F())
        for r in rs:
            p=F(r['presence']);rival=(total-p)/(len(rs)-1) if len(rs)>1 else F()
            z=(rival-p)/(rival+p) if rival+p else F()
            assert F(r['rival_mean'])==rival and F(r['pressure'])==z
            assert F(r['multiplier'])==prior.get(r['sponsor'],F(1))
            with localcontext() as ctx:
                ctx.prec=80
                expect=(D(r['multiplier'])*(1+D(spec['rho'])*D(z.numerator)/D(z.denominator))).quantize(D('1e-18')) if spec['CP'] else D(1)
            assert F(r['next_multiplier'])==F(expect)
            prior[r['sponsor']]=F(expect)
    for r in L.get('country_funding',[]):
        funding.append(dict(run=n,**r))
        with localcontext() as ctx:
            ctx.prec=80
            b=F(r['base']);expected=(D(b.numerator)/D(b.denominator)*D(r['multiplier'])).quantize(D('1e-18'))
        assert F(expected)==F(r['allocation']) and r['transaction']
    for a in L['entries']:assert F(a['index'])>F(spec['theta']) and a['decision_reference']

    for y in years:
        earth_output=load(H/'compute_earth.json')[str(y)]
        r=comp.get(y,dict(year=y,demand=dec(F(earth_output)*F(spec['x'])) if spec['CX'] else '0',output='0',sold='0',price=SET['reference_compute_price'] if spec['CX'] else '0',revenue='0',earth_compute_sector_output=earth_output))
        assert F(r['sold'])<=F(r['output']) and F(r['sold'])<=F(r['demand'])
        compute.append(dict(run=n,**r,plants_operating=sum(p['commission_year']<=y for p in L['plants']),hosting_bodies=len({p['body'] for p in L['plants'] if p['commission_year']<=y})))
    pp=defaultdict(list)
    for r in load(d/'program_years.json'):pp[r['body']].append(r)
    for p in load(d/'settlement_programs.json'):
        rs=pp[p['body']];paid=[int(x['year']) for x in rs if F(x['jobs'])>0];assert paid
        last=max(paid);why=''
        for x in rs:
            if F(x['jobs']):continue
            why='NO_ENVELOPE' if not F(x['envelope']) else 'EARLIER_PAYROLL_EXHAUSTED_ENVELOPE' if not F(x['budget_before']) else 'INSUFFICIENT_REMAINDER'
            lapses.append(dict(run=n,body=p['body'],sponsor=p['sponsor'],year=x['year'],reason=why,budget_before=x['budget_before'],envelope=x['envelope'],KP=spec['KP']))
        programs.append(dict(run=n,**p,last_paid_year=last,status='PAID' if last==years.stop-1 else 'LAPSED',reason='' if last==years.stop-1 else why,residents_2226=dec(final[p['body']]),jobs_2226=rs[-1]['jobs']))
    # Check program priority against actual opening residents for every sponsor-year.
    pops={(int(x['year']),x['body']):F(x['opening_residents']) for x in led}
    for y in years:
        for sp in load(d/'decision_years'/f'{y}_sponsor.json'):
            rows=sp.get('program_decisions',[])
            existing=[r for r in rows if r['existing']]
            ordered=sorted(existing,key=lambda r:(-pops[y,r['body']],r['body']) if spec['KP'] else (r['body'],))
            assert existing==ordered and all(r['existing'] for r in rows[:len(existing)])
            if rows:assert F(rows[0]['envelope'])-F(rows[-1]['budget_closing'])==sum((F(r['wages'])+F(r['housing_spending']) for r in rows),F())
    rev=defaultdict(lambda:defaultdict(F))
    active=defaultdict(dict);construction={}
    for p in load(next(d.glob('*_report.json*')))['non_ceres_chain']:
        for x in p['physical']:
            if x['stage']=='SOLD':rev[p['body'],x['year']]['mine']+=F(x['revenue'])
            if x['stage']=='EXTRACTED' and F(x['actual']):active[x['year'],p['material_family']][p['project_id']]=(p['body'],F(x['actual']))
            if x['stage']=='CONSTRUCTION':construction[x['tx']]=(p['body'],x['year'],F(x['amount']))
    for rs in pp.values():
        for r in rs:
            if F(r['housing_spending']):construction[r['housing_transaction']]=(r['body'],r['year'],F(r['housing_spending']))
    if (d/'housing_growth.csv.gz').exists() or (d/'housing_growth.csv').exists():
        for r in load(d/'housing_growth.csv'):
            if F(r['paid']):construction[r['transaction']]=(r['body'],int(r['year']),F(r['paid']))
    for r in L['plants']:
        if r.get('commission_transaction'):construction[r['commission_transaction']]=(r['body'],r['commission_year'],F(r['capital']))
    fq=F(C['local_demand']['currency_quantum']['value'])
    actual_lc=defaultdict(F);actual_pr=defaultdict(F);pr_weights=defaultdict(dict)
    for r in L['purchases']:
        y=r['year'];pid=r['project_id'];b=r['body']
        if r['kind']=='PROPELLANT':
            assert pid in active[y,SET['propellant_family']]
            actual_pr[y]+=F(r['amount']);pr_weights[y][pid]=F(r['amount'])
        else:
            assert r['kind']=='LOCAL_CONSTRUCTION' and len(r['parents'])==1
            parent=r['parents'][0];pb,py,pa=construction[parent];assert (pb,py)==(b,y)
            assert any(pid in active[y,f] and active[y,f][pid][0]==b for f in SET['construction_families'])
            actual_lc[parent]+=F(r['amount'])
    for parent,(b,y,amount) in construction.items():
        possible=any(any(bb==b for bb,_ in active[y,f].values()) for f in SET['construction_families'])
        expected=int(amount*F(spec['lam'])/fq)*fq if spec['LC'] and possible else F()
        assert actual_lc[parent]==expected,(n,parent,actual_lc[parent],expected)
    freight=defaultdict(F)
    for t in load(d/'freight_account.json')['transactions']:freight[t['year']]+=F(t['amount'])
    for y in years:
        eligible=active[y,SET['propellant_family']]
        expected=int(freight[y]*F(spec['phi'])/fq)*fq if spec['PR'] and eligible else F()
        assert actual_pr[y]==expected,(n,y,actual_pr[y],expected)
        purchase_audits.append(dict(run=n,year=y,freight=dec(freight[y]),propellant_spent=dec(actual_pr[y]),local_construction_spent=dec(sum((v for t,v in actual_lc.items() if construction[t][1]==y),F())),money_residual='0'))

    for r in L['plant_years']:rev[r['body'],r['year']]['compute']+=F(r['revenue'])
    for r in L['purchases']:rev[r['body'],r['year']][r['kind'].lower()]+=F(r['amount'])
    for b,rs in pp.items():
        for r in rs:rev[b,r['year']]['program_wages']+=F(r['wages'])
    for b in classes:
        for y in years:
            r=rev[b,y];revenue.append(dict(run=n,year=y,body=b,**{k:dec(r[k]) for k in ('mine','compute','propellant','local_construction','program_wages')},S_b=run_flux[b]['S_b'],flux_source=run_flux[b]['source']))
# All bodies in raw revenue, separately extract the requested union.
union=set(sorted(rank,key=rank.get)[:R['canon_count']])|{r['body'] for r in canon_rows}
write(H/'revenue_body_year.csv',revenue);write(H/'revenue_top15_union.csv',[r for r in revenue if r['body'] in union])
rt=defaultdict(lambda:defaultdict(F));rf={}
for r in revenue:
    if r['body'] not in union:continue
    k=r['run'],r['body']
    for f in ('mine','compute','propellant','local_construction','program_wages'):
        rt[k][f]+=F(r[f])
    if r['year']==years.stop-1:rf[k]=r
write(H/'revenue_top15_union_total.csv',[dict(run=n,body=b,**{f:dec(v) for f,v in d.items()},**{f+'_2226':rf[n,b][f] for f in d},S_b=rf[n,b]['S_b'],flux_source=rf[n,b]['flux_source']) for (n,b),d in sorted(rt.items())])
write(H/'chart_ready.csv',chart);write(H/'growth_yearly.csv',annual);write(H/'growth_summary.csv',summary);write(H/'population_class_region.csv',classrows);write(H/'canon_top15.csv',canon_rows)
write(H/'compute_market.csv',compute);write(H/'compute_plants.csv',plantrows);write(H/'compute_plant_year.csv',plant_year_rows);write(H/'purchase_audit.csv',purchase_audits);write(H/'programs_funded.csv',programs);write(H/'program_lapses.csv',lapses)
write(H/'country_funding.csv',funding);write(H/'country_pressure_yearly.csv',country);write(H/'country_pressure_decades.csv',decades);write(H/'sponsor_entries.csv',entrants);write(H/'new_purchase_records.csv',purchases)
totals={r['run']:F(r['residents_2226']) for r in summary};base=totals['G0'];best=max(totals,key=totals.get)
effects=[(label,a,b,totals[b]-totals[a]) for label,a,b in [('CX','G0','G1'),('PR','G0','G2'),('LC','G0','G3'),('CX+PR+LC','G0','G4'),('x and q doubled','G4','G5'),('KP','G4','G6'),('CP','G6','G7'),('SE','G7','G8'),('rho doubled, theta halved','G8','G9')]]
effects.append(('Net three-switch interaction','factorial','G4',totals['G4']-totals['G1']-totals['G2']-totals['G3']+2*base))
write(H/'conditional_effects.csv',[dict(effect=l,from_run=a,to_run=b,residents_added=dec(v)) for l,a,b,v in effects])
lines=['# Demand + country pressure — EXPERIMENTAL NONCANON','', 'LC preflight: inherited housing CAPEX pays the external construction/vendor account (local_demand.py grow_housing and habitat.py program_pay_anywhere); there was no local materials payment. New PR/LC are financial purchase allocations based on contemporaneous extracted output; they are not a second physical extraction or separately modeled commodity tonnage.','', '|Run|Residents 2226|Bodies occupied|Sponsors|Added vs G0|','|---|---:|---:|---:|---:|']
for z in summary:lines.append(f"|{z['run']}|{round(totals[z['run']])}|{z['bodies_2226']}|{z['sponsor_count']}|{round(totals[z['run']]-base)}|")
lines+=['','|Effect|From|To|Residents added|','|---|---|---|---:|']+[f'|{l}|{a}|{b}|{round(v)}|' for l,a,b,v in effects]
lines+=['','CX×PR×LC individual pair interactions are not identified by this grid; the net interaction is measured.','', '|Run|Canon top-15 matches|Programs founded|Paid 2226|Lapsed 2226|Compute plants|Entries|','|---|---:|---:|---:|---:|---:|---:|']
for n in names:
    p=[r for r in programs if r['run']==n];matches=sum(r['run']==n and bool(r['canon_rank']) and int(r['canon_rank'])<=15 for r in canon_rows)
    lines.append(f"|{n}|{matches}|{len(p)}|{sum(r['status']=='PAID' for r in p)}|{sum(r['status']=='LAPSED' for r in p)}|{len(data[n]['plants'])}|{len(data[n]['entries'])}|")
lines+=['','## Top 15 comparison','','|Rank|Canon|G0|G4|G6|G8|G9|','|---:|---|---|---|---|---|---|']
for i in range(1,R['canon_count']+1):
    cb=next(b for b in rank if rank[b]==i)
    rs=[next(r for r in canon_rows if r['run']==n and r['rank']==i) for n in ('G0','G4','G6','G8','G9')]
    lines.append('|'+ '|'.join([str(i),cb+' ('+str(round(F(canon[cb])))+')']+[r['body']+' ('+str(round(F(r['residents'])))+')' for r in rs])+'|')
lines+=['','## Population by class and region in final year','','|Group|Name|'+'|'.join(names)+'|','|---|---|'+'|'.join(['---:']*len(names))+'|']
cl={(r['run'],r['group'],r['name']):F(r['residents']) for r in classrows if r['year']==years.stop-1}
for g,k in sorted({(r['group'],r['name']) for r in classrows}):
    lines.append('|'+ '|'.join([g,k]+[str(round(cl[n,g,k])) for n in names])+'|')
lines+=['','## Public data and controls','',f"Flux records: {len(flux)}; class defaults: {sum(r['source'].startswith('CLASS') for r in flux.values())}. See flux.json and revenue_body_year.csv. No hidden-world data exported. G0 was replayed using the final copied model source; the initial exact gate and identity are retained separately.",f'Highest population: {best}. Explorer: G0 and {best}.']
for n in ('S0_A0','S0_C'):
    k=load(H/'runs'/n/'bundle_checks.json');prior=H.parent/'sizeaware_kt_20261229'/'runs'/n
    assert load(H/'runs'/n/'bundle_strict_money_failures.csv')==load(prior/'bundle_strict_money_failures.csv')
    lines.append(f"- {n}: step 4 PASS; exact global money FAIL - inherited; {k['nonzero_kernel_callbacks']} callbacks, residual {k['kernel_net']}.")
lines+=['','Killed runs: '+(', '.join(n for n in (*names,'S0_A0','S0_C') if 'WORKER exit 137' in (H/(n+'.log')).read_text()) or 'none')+'.']
# Function source line counts, including shared hooks separately.
tree=ast.parse((H/'demand.py').read_text());lens={n.name:n.end_lineno-n.lineno+1 for n in tree.body if isinstance(n,ast.FunctionDef)}
linegroups={'CX':['compute','load_inputs'],'PR':['propellant'],'LC':['local_purchase','housing_purchases'],'KP':[],'CP':['multiplier','country_year'],'SE':['enter','install_roster','restore_entries'],'Shared':['on','val','sha','split','ledger','income','active_output']}
line_rows=[dict(switch=k,demand_module_lines=sum(lens[x] for x in fs),functions=';'.join(fs)) for k,fs in linegroups.items()]
line_rows.append(dict(switch='KP',demand_module_lines=0,functions='habitat.py: 2 new lines, 1 loop replacement'))
write(H/'switch_line_counts.csv',line_rows)
lines+=['','## Source line counts (domain functions; shared integration hooks separately)','','|Switch|Lines in demand.py|Functions|','|---|---:|---|']+[f"|{r['switch']}|{r['demand_module_lines']}|{r['functions']}|" for r in line_rows]
lines+=['','See conditional_effects.csv, compute_market.csv, compute_plants.csv, programs_funded.csv, program_lapses.csv, country_pressure_yearly.csv, country_pressure_decades.csv, sponsor_entries.csv, population_class_region.csv, revenue_top15_union.csv, chart_ready.csv, switch_line_counts.csv.']

for n in dict.fromkeys(('G0',best)):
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
    plant_by_body=defaultdict(list);plant_by_year=defaultdict(list)
    for x in data[n]['plants']:plant_by_body[x['body']].append(x)
    for x in data[n]['plant_years']:
        if F(x['revenue'])>0:plant_by_year[x['body'],x['year']].append(x)
    for r in body:
        b=r['body'];y=int(r['year']);l=ld[b,y];ss=[x for x in sites[b] if x['commission_year'] is not None and x['commission_year']<=y]
        active=[x for x in ss if y==x['commission_year'] or y in x['sale_years']]
        lp=[x for x in projects[b] if x['start_year']<=y]
        installed=[x for x in lp if (x.get('installed_year') or 10**9)<=y]
        orbital=sum(z<=y for z in nodeyears[b]);sales=sum(y in x['sale_years'] for x in ss);owners={assets[x['project_id']]['owner'] for x in ss if x['project_id'] in assets}|({'settlement:'+b} if installed else set())
        plants=[x for x in plant_by_body[b] if x['commission_year']<=y]
        paid_plants=plant_by_year[b,y]
        p=F(r['residents']);label='SETTLEMENT' if p>=threshold else 'OUTPOST' if p else 'NONE_HERE'
        outrows.append(dict(body_id=b,year=y,status=label,residents=r['residents'],base_jobs=r['site_jobs'],service_jobs=r['inherited_service_jobs'],paid_local_jobs=r['local_jobs'],births=r['births'],deaths=r['deaths'],departures=r['departures'],commissioned_sites_to_date=len(ss)+len(plants),sites_operating=len(active)+len(paid_plants),local_capacity_projects_to_date=len(lp),orbital_nodes=orbital,sales_that_year=sales+len(paid_plants),distinct_owners=len(owners|{x['owner'] for x in plants}),surface_status=status(ss or plants),orbital_status=status(orbital),institutions_status=status(F(l['institutional_jobs'])+program_jobs.get((b,y),F())),populations_status=status(p),flows_status=status(sales or paid_plants),local_capacity_status=status(installed)))
    assert len(outrows)==90*201
    with (legacy/'body_year.csv').open() as f:header=next(csv.reader(f))
    assert list(outrows[0])==header
    write(out/'body_year.csv',outrows)
    local_year={int(r['year']):r for r in load(d/'local_yearly.csv')}; owner_year={int(r['year']):r for r in load(d/'owner_yearly.csv')}
    write(out/'yearly_totals.csv',[dict(year=x['year'],residents=x['residents'],outposts=sum(r['status']=='OUTPOST' for r in outrows if r['year']==int(x['year'])),settlements=sum(r['status']=='SETTLEMENT' for r in outrows if r['year']==int(x['year'])),sites_operating=sum(r['sites_operating'] for r in outrows if r['year']==int(x['year'])),projects_started=int(F(local_year[int(x['year'])]['projects_started']))+program_starts[int(x['year'])]+sum(p['start_year']==int(x['year']) for p in data[n]['plants']),sales=sum(r['sales_that_year'] for r in outrows if r['year']==int(x['year'])),idle_mine_balance=owner_year[int(x['year'])]['stranded_balance']) for x in annual if x['run']==n])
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
    for x in data[n]['plants']:
        projectrows.append(dict(project_id=x['project_id'],body_id=x['body'],kind='COMPUTE',family='',need='COMPUTE',owner=x['owner'],operator=x['sponsor'],start_year=x['start_year'],year_commissioned=x['commission_year'] if x['commission_year']<years.stop else '',funding_source='sponsor compute',decision_reference=x['decision_reference'],study_reference=x['study_reference'],funding_decision_reference=x['funding_transaction'],parent_project='',stopped_operating_year=''))
    assert len({r['project_id'] for r in projectrows})==len(projectrows) and all(r['decision_reference'] for r in projectrows)
    with (legacy/'projects.csv').open() as f:assert list(projectrows[0])==next(csv.reader(f))
    write(out/'projects.csv',sorted(projectrows,key=lambda r:r['project_id']))
    with (out/'README.md').open('a') as f:f.write('Orbit is the existing semimajor axis in AU (source navigation grade may be zero); radius is km; mass derived from GM/G in kg. Unmatched or missing data left blank. Stop year is last active year, not formal closure. Mining funding labels use recorded decisions.\n')

(H/"REPORT.md").write_text("\n".join(lines)+"\n")
shutil.copyfile(H/"demand-supervisor.log",H/"supervisor_history.log")
print("REPORT_COMPLETE",best,flush=True)
