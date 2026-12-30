"""Read public records; no reruns except final-source exact control, no model changes."""
import csv,gzip,json,hashlib,shutil,ast,subprocess,statistics
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from collections import defaultdict,Counter
H=Path(__file__).resolve().parent
C=json.loads((H/'local_demand_settings.json').read_text());SET=json.loads((H/'capital_settings.json').read_text())
R=json.loads((H/'report_place_settings.json').read_text());years=range(C['clock']['start_year'],C['clock']['end_year']+1)
names=list(SET['grid']);legacy=H.parent/'explorer_data_kt_20261228';prior=H.parent/'demand_kt_20261229'
def load(p):
    if not p.exists():p=Path(str(p)+'.gz')
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt') as f:return list(csv.DictReader(f)) if '.csv' in p.name else json.load(f)
def write(p,rs,fields=None):
    if not rs and not fields:return
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
def dec(v):
    v=F(v)
    with localcontext() as c:c.prec=80;return str(D(v.numerator)/D(v.denominator))
def decade(y):return years.start+(y-years.start)//10*10
# Final source replay if integration fixes landed after initial H0.
h0=H/'runs'/'H0';identity=load(h0/'input_identity.json')
sources={'capital_source_sha256':'capital.py','local_source_sha256':'local_demand.py','demand_source_sha256':'demand.py','checkpoint_source_sha256':'checkpoint_gate.py','fast_source_sha256':'fast_runtime.py','habitat_source_sha256':'habitat.py'}
if any(identity.get(k)!=hashlib.sha256((H/f).read_bytes()).hexdigest() for k,f in sources.items()):
    backup=H/'interrupted_H0_pre_final';backup.mkdir(exist_ok=True)
    shutil.copyfile(h0/'bundle_exact_gate_G7.json',H/'H0_initial_exact.json')
    shutil.move(str(h0),str(backup/'H0'));shutil.move(str(H/'H0.log'),str(backup/'H0.log'))
    print('FINAL_SOURCE_H0_REPLAY',flush=True);subprocess.run(['bash','suite.sh','H0'],cwd=H,check=True)
    if (h0/'private_history').exists():shutil.rmtree(h0/'private_history')
assert all(load(h0/'bundle_exact_gate_G7.json').values())
catalog=load(prior/'explorer'/'G7'/'body_catalog.csv');classes={r['body_id']:r['class'] for r in catalog};rung=load(H/'region_ladder.json')
canon={r['body_id']:r['canon_population'] for r in load(legacy/'canon_comparison.csv')}
rank={b:i+1 for i,b in enumerate(sorted((b for b in canon if canon[b]),key=lambda b:(-F(canon[b]),b)))}
# Opening questions: all incumbents and all decades, no hidden data.
past=load(prior/'country_pressure_decades.csv');g7={r['sponsor']:r for r in past if r['run']=='G7' and int(r['year'])==years.stop-1};g8={r['sponsor']:r for r in past if r['run']=='G8' and int(r['year'])==years.stop-1}
largest=sorted(g7,key=lambda s:-F(g7[s]['presence']))[:10]
write(H/'G7_G8_country_decades.csv',[r for r in past if r['run'] in ('G7','G8')])
write(H/'G7_G8_incumbent_decades.csv',[r for r in past if r['run'] in ('G7','G8') and r['sponsor'] in g7])
write(H/'G7_G8_top10_pressure.csv',[r for r in past if r['run'] in ('G7','G8') and r['sponsor'] in largest])
lines=['# Capital + growth levers — EXPERIMENTAL NONCANON','','## Opening questions','',
'1. Natural increase already exists: settlements.py:200–216; settings.json:44–47. P = opening residents + founders + arrivals, density = P/housing. Birth rate = .02/(1+density); death rate = .008+.004*density/(1+density). Departures follow jobs. Exact annual population identity in local_demand.py. Rates are inherited PLACEHOLDER.','2. Institutional/program/compute wage per job was fixed at .004 (engine_settings.json:36, local_demand.py:72,191); mining and local supplier payroll paid from shares of revenue, .15 and .5, rather than a body-specific posted wage. WP adjusts paid job equivalents within those revenue envelopes and posted institutional/program wages.','3. G7/G8: see G7_G8_incumbent_decades.csv and G7_G8_top10_pressure.csv. Mean rival presence declined for all ten largest G7 incumbents at 2226; individual pressure need not decline because own presence changed.','',
'|Incumbent|G7 presence|G8 presence|G7 rival mean|G8 rival mean|G7 Z|G8 Z|','|---|---:|---:|---:|---:|---:|---:|']
for s in largest:
    a,b=g7[s],g8[s];lines.append(f"|{s}|{round(F(a['presence']))}|{round(F(b['presence']))}|{round(F(a['rival_mean']))}|{round(F(b['rival_mean']))}|{float(F(a['pressure'])):.4f}|{float(F(b['pressure'])):.4f}|")
lines+=['','## Baseline and authored settings','', 'H0 = committed G7, all six new switches off, SE off. Mobilization .01, sponsor share .25, propulsion progress .01, migration .25, workforce .50, housing growth .15, threshold .70, housing base 1000, HK/NM/NM2/CR/VF on, j0 300, p .10, rho crowding 100, er 1.0, CX x 1e-10, q 10, n_c 30, k_c .1, PR phi .25, LC lam .25, KP and CP on, country rho .05, SE off. Full resolved values in runs/H0/input_identity.json. All new dials in capital_settings.json labelled PLACEHOLDER.','AG normalisation uses one resident as the scale and zero-resident cost factor one. Learning uses shipped goods quantity as the inherited mass proxy and cumulative capacity built, with one unit as initial learning reference. Loans use existing expected net revenue, conservative simple interest underwriting and straight-line principal repayment. Revenue-free programs cannot borrow. Write-offs cancel receivables, not cash.','']
summary=[];annual=[];chart=[];canonrows=[];classrows=[];wages=[];learning=[];loans=[];payments=[];refusals=[];lender=[];funding=[];pressure=[];entries=[];loan_funding=[];failed=[];decade_loans=defaultdict(Counter);vol=[];diag=[];diagbody=[];settlement_diag=[];data={};ledgers={}
for n in names:
    d=H/'runs'/n;spec=load(d/'input_identity.json')['settings'];z=load(d/'bundle_summary.csv')[0];inv=load(d/'inventory.json');checks=load(d/'bundle_checks.json')
    assert checks['global_money_zero'] and checks['body_money_zero'] and checks['missing_decisions']==checks['population_nonzero']==0
    z.update(spec['capital_bundle'],sponsor_count=len(inv['sponsor_catalog']),peak_rss_kib=max(int(r['peak_rss_kib']) for r in load(d/'progress_yearly.csv')));summary.append(z)
    annual+=load(d/'bundle_yearly.csv')
    led=load(d/'bundle_ledger.csv.gz');
    assert len(led)==len(classes)*len(years)
    final={r['body']:F(r['residents']) for r in led if int(r['year'])==years.stop-1}
    if n in ('H0','H1','H3'):
        for r in led:
            opening=F(r['opening_residents'])+F(r['founders']);v=max(F(),F(r['jobs'])-F(spec['workforce_fraction'])*opening);room=max(F(),F(r['housing'])-opening)
            why='housing' if v>0 and room<=v/F(spec['workforce_fraction']) else 'jobs' if v==0 or room>v/F(spec['workforce_fraction']) else 'nothing'
            settlement_diag.append(dict(run=n,year=r['year'],body=r['body'],reason=why,vacancies=str(v),housing_room=str(room)))
    canonrows.extend(dict(run=n,rank=i,body=b,residents=round(final[b]),canon_rank=rank.get(b,''),canon_population=canon.get(b,'')) for i,b in enumerate(sorted(final,key=lambda b:(-final[b],b))[:R['canon_count']],1))
    by=defaultdict(F)
    for r in led:
        b=r['body'];y=int(r['year']);p=F(r['residents']);region=rung['rungs'][rung['body_rung'][b]]
        chart.append(dict(run=n,year=y,body=b,residents=round(p),body_class=classes[b],region=region))
        by[y,'class',classes[b]]+=p;by[y,'region',region]+=p
    classrows.extend(dict(run=n,year=y,group=t,name=k,residents=dec(v)) for (y,t,k),v in sorted(by.items()))
    L=load(d/'demand_records.json');cap=load(d/'capital_records.json')
    ent={r['sponsor']:r['year'] for r in L['entries']};entries.extend(dict(run=n,**r) for r in L['entries'])
    cp=defaultdict(list);pv={}
    if n in ('H0','H1','H3'):
        choices=defaultdict(list)
        for t in load(d/'choices.json'):choices[t['year'],t['project_id']].append(t)
        # no-deposit choices are actual evaluated candidates, even when no start follows.
        # use the project id and observed choice result, not an assumed body class.

    for r in L['country']:cp[r['year']].append(r)
    for y in years:
        active={s for s in inv['sponsor_catalog'] if ent.get(s,years.start)<=y}
        assert {r['sponsor'] for r in cp[y]}==active
        br=load(d/'decision_years'/f'{y}_body.json');sr=load(d/'decision_years'/f'{y}_sponsor.json');cr=load(d/'decision_years'/f'{y}_candidate.json')
        assert len(br)==len(classes)==len({r['body'] for r in br}) and {r['sponsor'] for r in sr}==active
        assert all(r['study_reference'] and r['study_receipt'] for r in cr)
        if n in ('H0','H1','H3'):
            # Actual eligible mine candidates; no-housing/jobs are demographic constraints, not prerequisites for mining starts.
            for r in cr:
                reason={'STARTED':'nothing','UNAFFORDABLE':'cash','NOT_SELECTED':'funding order','SELECTED_NOT_STARTED':'demand'}.get(r['outcome'],'other')
                if r['outcome']=='SELECTED_NOT_STARTED':reason='other'
                actual=choices.get((y,r['project']),[])
                if r['outcome']!='STARTED' and actual:
                    if all(t['result']=='no_deposit' for t in actual):reason='deposit'
                    elif all(t['result'] in ('no_deposit','payback_test') for t in actual):reason='demand'
                    elif all(t['result'] in ('not_affordable','share_limit') for t in actual):reason='cash'
                diagbody.append(dict(run=n,year=y,body=r['body'],project=r['project'],reason=reason))
        rs=cp[y];total=sum((F(r['presence']) for r in rs),F())
        for r in rs:
            p=F(r['presence']);rv=max((F(t['presence']) for t in rs if t['sponsor']!=r['sponsor']),default=F()) if spec['capital_bundle']['CP2'] else (total-p)/(len(rs)-1) if len(rs)>1 else F()
            assert F(r['rival_mean'])==rv
            zz=(rv-p)/(rv+p) if rv+p else F();assert F(r['pressure'])==zz
            assert F(r['multiplier'])==pv.get(r['sponsor'],F(1))
            with localcontext() as ctx:
                ctx.prec=80;expected=(D(r['multiplier'])*(1+D(spec['demand_bundle']['rho'])*D(zz.numerator)/D(zz.denominator))).quantize(D('1e-18'))
            assert F(r['next_multiplier'])==F(expected);pv[r['sponsor']]=F(expected)
            if n in ('H0','K1','K2') and ((y-years.start)%10==0 or y==years.stop-1):pressure.append(dict(run=n,**r))
    funding.extend(dict(run=n,**r) for r in L['country_funding'])
    for r in cap['loans'].values():
        assert r['transaction'] and r['decision_reference'] and r['study_reference'] and r['study_receipt']
        loans.append(dict(run=n,**r));decade_loans[n,decade(r['year'])]['volume']+=F(r['original'])
    for r in cap['decisions']:
        assert r['study_reference'] and r['study_receipt'] and r['decision_reference']
        pass
    write(d/'lender_decisions.csv',[dict(run=n,**r) for r in cap['decisions']])
    for r in cap['payments']:
        if F(r['interest_paid'])+F(r['principal_paid']):assert r['transaction']
        payments.append(dict(run=n,**r));g=decade_loans[n,decade(r['year'])]
        for k in ('interest_paid','principal_paid','writeoff'):g[k]+=F(r[k])
        g['projects_lost']+=r['status']=='WRITTEN_OFF'
    for r in cap['loan_years']:lender.append(dict(run=n,**r))
    loan_funding.extend(dict(run=n,**r) for r in cap['funding']);failed.extend(dict(run=n,**r) for r in cap['lender_failures'])
    for r in cap['learning']:
        if (r['year']-years.start)%10==0 or r['year']==years.stop-1:learning.append(dict(run=n,**r))
    ww={(r['year'],r['body']):r for r in cap['wages']}
    for y in years:
        for b in classes:wages.append(dict(run=n,year=y,body=b,**{k:v for k,v in ww.get((y,b),{'wage':'0.004','next_wage':'0.004','vacancy_rate':'','pull':'1'}).items() if k not in ('year','body')}))
    # Independent principal bridge; exact interest/payment ledger and write-off identity.
    bypid=defaultdict(list)
    for r in cap['payments']:bypid[r['project']].append(r)
    for pid,r in cap['loans'].items():
        principal=F(r['original']);arrears=F()
        for t in bypid[pid]:
            principal-=F(t['principal_paid']);arrears=F(t['interest_due'])-F(t['interest_paid'])
            if t['status']=='WRITTEN_OFF':assert F(t['writeoff'])==principal+arrears;principal=arrears=F()
            assert principal==F(t['principal_remaining']) and arrears==F(t['arrears'])
        assert principal==F(r['principal']) and arrears==F(r['arrears'])
    for r in L['plant_years']:
        assert F(r['revenue'])==sum(F(r[k]) for k in ('wages','owner_return','local_reinvestment','reserve'))+F(r.get('debt_service','0'))
    if n in ('J5','J6','H1','H7'):
        pops={int(r['year']):F(r['residents']) for r in load(d/'bundle_yearly.csv')};orig=defaultdict(F)
        for r in cap['loans'].values():orig[r['year']]+=F(r['original'])
        for y in years:
            a=pops[y]-pops.get(y-1,pops[y]);b=orig[y]-orig[y-1];vol.append(dict(run=n,year=y,population_change=round(a),loan_change=dec(b)))
# Raw requested tables and attribution.
union=set(sorted(rank,key=rank.get)[:15])|{r['body'] for r in canonrows}
write(H/'capital_summary.csv',summary);write(H/'growth_yearly.csv',annual);write(H/'chart_ready.csv',chart);write(H/'population_class_region.csv',classrows);write(H/'canon_top15.csv',canonrows)
write(H/'wage_body_year.csv',[r for r in wages if r['body'] in union]);write(H/'learning_decades.csv',learning);write(H/'loans.csv',loans);write(H/'loan_payments.csv',payments);write(H/'lender_balance_yearly.csv',lender);write(H/'lender_funding.csv',loan_funding);write(H/'lender_failures.csv',failed,['run','year','lender','reason']);write(H/'volatility_yearly.csv',vol)
write(H/'country_pressure_decades.csv',pressure);write(H/'sponsor_entries.csv',entries);write(H/'country_funding.csv',funding)
for n in names:
    if SET['grid'][n]['LN']:
        for y in range(years.start,years.stop,10):decade_loans[n,y]
for (n,y),g in sorted(decade_loans.items()):
    end=min(y+9,years.stop-1);g['outstanding']=sum((F(r['outstanding']) for r in lender if r['run']==n and r['year']==end),F())
write(H/'loans_decades.csv',[dict(run=n,decade=y,**{k:dec(g[k]) for k in ('volume','interest_paid','principal_paid','writeoff','outstanding')},projects_lost=g['projects_lost']) for (n,y),g in sorted(decade_loans.items())])
# Implied national investment share, all represented economies aggregated using exact public existing boundary.
import sys
root=H.parents[4];sys.path[:0]=[str(root),str(root/"src"),str(root/"simulation/offworld_mvp/phase3b/kernel")]
from simulation.offworld_mvp.build8.country_capital_input import load_investment_capacity
from simulation.offworld_mvp.build8.route1_gate1 import EARTH_V4_ROOT
capacities,_=load_investment_capacity(EARTH_V4_ROOT,end_year=years.stop-1)
from simulation.offworld_mvp.build7.generated_campaign import load_prospecting_scenario
unit=F(load_prospecting_scenario().investment_proxy_units_per_model_currency)
byfund=defaultdict(F);countries=defaultdict(set)
for r in funding:
    k=r['run'],r['sponsor'],r['year'];byfund[k]+=F(r['allocation']);countries[k].add(r['country'])
shares=[]
for r in pressure:
    k=r['run'],r['sponsor'],r['year']
    if k not in countries:continue
    den=sum((F(capacities[iso,r['year']]) for iso in countries[k]),F())
    shares.append(dict(run=r['run'],year=r['year'],sponsor=r['sponsor'],mapped_economies=';'.join(sorted(countries[k])),budget=dec(byfund[k]),investment=dec(den),share=dec(byfund[k]*unit/den) if den else ''))
write(H/'national_investment_share.csv',shares)
for r in diagbody:diag.append((r['run'],r['year'],r['reason']))
counts=Counter(diag);total=Counter((n,y) for n,y,r in diag)
write(H/'binding_constraints_yearly.csv',[dict(run=n,year=y,reason=r,count=counts[n,y,r],eligible=total[n,y],share=dec(F(counts[n,y,r],total[n,y])) if total[n,y] else '0') for n in ('H0','H1','H3') for y in years for r in ('cash','deposit','housing','jobs','demand','funding order','nothing','other')])
write(H/'binding_constraints_body.csv',[r for r in diagbody if r['body'] in union]);write(H/'settlement_binding_constraints.csv',[r for r in settlement_diag if r['body'] in union])
totals={r['run']:F(r['residents_2226']) for r in summary};base=totals['H0'];best=max(totals,key=totals.get)
effects=[(n,totals[n]-base) for n in names]
effects.extend([('H5 interaction',totals['H5']-totals['H1']-totals['H3']+base),('J4 interaction',totals['J4']-totals['J1']-totals['J2']-totals['J3']+2*base)])
write(H/'conditional_effects.csv',[dict(effect=n,residents_added=dec(v)) for n,v in effects])
lines+=['## Attribution','','|Run|Residents|Occupied|Sponsors|Added vs H0|','|---|---:|---:|---:|---:|']+[f"|{z['run']}|{round(totals[z['run']])}|{z['bodies_2226']}|{z['sponsor_count']}|{round(totals[z['run']]-base)}|" for z in summary]
lines+=['','Interactions: '+', '.join(f"{n}: {round(v)}" for n,v in effects[-2:]),'','## Top 15 comparison','','|Rank|Canon|H0|J4|K1|H5|H7|J6|','|---|---|---|---|---|---|---|---|']
for i in range(1,16):
    b=next(b for b in rank if rank[b]==i);rs=[next(r for r in canonrows if r['run']==n and r['rank']==i) for n in ('H0','J4','K1','H5','H7','J6')]
    lines.append('|'+ '|'.join([str(i),b+' ('+str(round(F(canon[b])))+')']+[r['body']+' ('+str(r['residents'])+')' for r in rs])+'|')
lines+=['','Top-15 overlaps: '+', '.join(n+': '+str(sum(r['run']==n and bool(r['canon_rank']) and int(r['canon_rank'])<=15 for r in canonrows)) for n in names),'','Binding constraint shares use observed eligible mine proposals as denominator, not all body-years. Deposit/housing/job constraints are not eligibility filters on a mine proposal; zero therefore does not imply that these constraints never affected settlement. See body-year and owner choice records.','','## Controls','',f'Highest population: {best}. Explorer: H0 and {best}.']
for n in ('S0_A0','S0_C'):
    k=load(H/'runs'/n/'bundle_checks.json');assert load(H/'runs'/n/'bundle_strict_money_failures.csv')==load(prior/'runs'/n/'bundle_strict_money_failures.csv')
    lines.append(f"- {n}: step 4 PASS; global money FAIL - inherited; {k['nonzero_kernel_callbacks']} callbacks, residual {k['kernel_net']}.")
lines+=['','Killed runs: '+(', '.join(n for n in (*names,'S0_A0','S0_C') if 'WORKER exit 137' in (H/(n+'.log')).read_text()) or 'none')+'.']
tree=ast.parse((H/'capital.py').read_text());lens={n.name:n.end_lineno-n.lineno+1 for n in tree.body if isinstance(n,ast.FunctionDef)}
groups={'LN':['seed','quote','issue','service','mine_quote'],'LA':['lenders','account'],'AG':['job_factor','housing_factor'],'LR':['begin','end'],'WP':['wage','pull','wage_end'],'CP2':[],'Shared':['on','val','active','ledger','powd']}
write(H/'switch_line_counts.csv',[dict(switch=k,domain_lines=sum(lens[x] for x in fs),functions=';'.join(fs),integration='1 replacement in demand.py' if k=='CP2' else 'see copied call sites') for k,fs in groups.items()])
for n in dict.fromkeys(('H0',best)):
    d=H/'runs'/n;out=H/'explorer'/n;out.mkdir(parents=True,exist_ok=True);data[n]=load(d/'demand_records.json');ledgers[n]=load(d/'bundle_ledger.csv.gz')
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
shutil.copyfile(H/"capital-supervisor.log",H/"supervisor_history.log")
print("REPORT_COMPLETE",best,flush=True)
