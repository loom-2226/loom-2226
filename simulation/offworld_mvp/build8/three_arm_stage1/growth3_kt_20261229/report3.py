"""Read only public recorded run outputs and write experiment report + explorer."""
import csv,gzip,json,hashlib,shutil,subprocess
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
from decimal import Decimal as D,localcontext
H=Path(__file__).resolve().parent
C=json.loads((H/'local_demand_settings.json').read_text()); S=json.loads((H/'growth3_settings.json').read_text());names=list(S['grid'])
def load(p):
    if not p.exists():p=Path(str(p)+'.gz')
    op=gzip.open if p.suffix=='.gz' else open
    with op(p,'rt') as f:return list(csv.DictReader(f)) if '.csv' in p.name else json.load(f)
def write(p,rs):
    if not rs:return
    with p.open('w',newline='') as h:w=csv.DictWriter(h,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def dec(x):
    with localcontext() as c:c.prec=80;return str(D(x.numerator)/D(x.denominator))
# An off-switch-only implementation correction happened after the first B0/B1.
# Re-run those cases against the final sources before publishing; compare exact outputs.
for name in names[:2]:
    directory=H/'runs'/name
    ident=load(directory/'input_identity.json')
    if any(ident[k]!=hashlib.sha256((H/f).read_bytes()).hexdigest() for k,f in [('fast_source_sha256','fast_runtime.py'),('local_source_sha256','local_demand.py')]):
        old=H/('interrupted_'+name+'_pre_payroll_fix')
        assert not old.exists()
        directory.rename(old)
        print('FINAL_SOURCE_REPLAY',name,flush=True)
        subprocess.run(['bash','suite.sh',name],cwd=H,check=True)
        for field in ('ordered_kernel_digest.json','bundle_summary.csv','bundle_yearly.csv','bundle_ledger.csv.gz'):
            assert load(directory/field)==load(old/field),(name,field)
        shutil.rmtree(directory/'private_history',ignore_errors=True)
summ=[];annual=[];all_bodies=[];tops=[];first=[];empty=[];sponsors=[];ledgers={};ledger_totals=[]
baseline_empty=None
for n in names:
    d=H/'runs'/n
    checks=load(d/'bundle_checks.json');assert checks['population_nonzero']==checks['missing_decisions']==0 and checks['global_money_zero']
    sy=load(d/'bundle_yearly.csv');annual+=sy
    z=load(d/'bundle_summary.csv')[0];z['peak_rss_kib']=max(int(load(d/'summary.json')['peak_rss_kib']),max(int(x['peak_rss_kib']) for x in load(d/'progress_yearly.csv')))
    market=load(d/'market_checks.json'); fam=max(market['families'],key=lambda r:F(r['max_price']));z['max_price_model_currency']=fam['max_price'];z['max_price_family']=fam['family']
    for k,v in S['grid'][n].items():z[k]=v
    summ.append(z)
    sponsors+=load(d/'bundle_sponsor_summary.csv')
    ledger=load(d/'bundle_ledger.csv.gz');ledgers[n]=ledger
    ledger_totals.append(dict(run=n,**{k:dec(sum((F(r[k]) for r in ledger),F())) for k in ('arrivals','departures','founders','births','deaths','arrivals_mine','arrivals_service','arrivals_local','arrivals_institutional','wages_paid','housing_spending','institutional_jobs','institutional_unfunded','population_change')}))
    bybody=defaultdict(list)
    for r in ledger:bybody[r['body']].append(r)
    final={b:F(rs[-1]['residents']) for b,rs in bybody.items()}
    if baseline_empty is None:baseline_empty={b for b,v in final.items() if v<1}
    top=sorted(final,key=lambda b:(-final[b],b))[:5]
    for i,b in enumerate(top,1):tops.append(dict(run=n,rank=i,body=b,residents=dec(final[b])))
    for b in set(top)|set(S['report_bodies']):all_bodies.extend(bybody[b])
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
attrib=[dict(run=r['run'],switch='baseline' if i==0 else 'all' if i==6 else list(S['switches_default'])[i-1],residents=r['residents_2226'],added=dec(F(r['residents_2226'])-base),bodies=r['bodies_2226']) for i,r in enumerate(summ)]
interaction=last-base-sum((F(r['added']) for r in attrib[1:6]),F())
attrib.append(dict(run='interaction',switch='interaction',residents='',added=dec(interaction),bodies=''))
for name,rows in [('growth_summary.csv',summ),('growth_yearly.csv',annual),('growth_attribution.csv',attrib),('selected_bodies_yearly.csv',all_bodies),('largest_bodies.csv',tops),('first_settled.csv',first),('empty_bodies.csv',empty),('sponsor_summary.csv',sponsors),('attribution_ledger_totals.csv',ledger_totals)]:write(H/name,rows)
with gzip.open(H/'attribution_ledger.csv.gz','wt',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(ledgers[names[0]][0]));w.writeheader()
    for n in names:w.writerows(ledgers[n])
strongest=max(attrib[1:6],key=lambda x:F(x['added']))
lines=['# Growth bundle 3 — EXPERIMENTAL NONCANON','', 'All switches PLACEHOLDER. Exact B0 gate, Ceres and S0 controls in run folders.','', '|Run|Switch|2226 residents|Added on B0|Bodies|','|---|---|---:|---:|---:|']
for r in attrib:lines.append('|'+ '|'.join([r['run'],r['switch'],str(round(float(r['residents']),3)) if r['residents'] else '',str(round(float(r['added']),3)),str(r['bodies'])])+'|')
finalyear=next(r for r in reversed(annual) if r['run']==names[-1]); blockers=Counter(r['first_blocker'] for r in empty if r['run']==names[-1]); blockertext=', '.join(f'{count} {reason}' for reason,count in sorted(blockers.items())) or 'none'
lines+=['',f"{strongest['switch']} drove the largest single-switch population gain.",f"In 2226, remaining empty-body blockers were {blockertext}; {finalyear['housing_limited_body_years']} bodies were housing-limited and {finalyear['institutional_unfunded_jobs']} institutional jobs were unfunded.",'','Peak RSS per run is recorded in growth_summary.csv; public annual histories and decisions retained.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
# B6 explorer body-year schema; public recorded body/job/asset/flow data only.
d=H/'runs'/names[-1];out=H/'explorer';out.mkdir(exist_ok=True)
legacy=H.parent/'explorer_data_kt_20261228'
shutil.copyfile(legacy/'body_catalog.csv',out/'body_catalog.csv')
body=load(d/'local_body_year.csv');life=load(d/'site_lifecycle.json');local=load(d/'local_capacity_projects.json');nodes=load(d/'frontier_nodes.json');inv=load(d/'inventory.json')
ld={(r['body'],int(r['year'])):r for r in ledgers[names[-1]]}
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
write(out/'yearly_totals.csv',[dict(year=x['year'],residents=x['residents'],outposts=sum(r['status']=='OUTPOST' for r in outrows if r['year']==int(x['year'])),settlements=sum(r['status']=='SETTLEMENT' for r in outrows if r['year']==int(x['year'])),sites_operating=sum(r['sites_operating'] for r in outrows if r['year']==int(x['year'])),projects_started=local_year[int(x['year'])]['projects_started'],sales=sum(r['sales_that_year'] for r in outrows if r['year']==int(x['year'])),idle_mine_balance=owner_year[int(x['year'])]['stranded_balance']) for x in annual if x['run']==names[-1]])
(out/'README.md').write_text('B6 public body-year projection with the original explorer schema. Institutional jobs remain separately available in the attribution ledger; orbital counts use recorded frontier nodes; no hidden values.\n')
print('REPORT COMPLETE',flush=True)
