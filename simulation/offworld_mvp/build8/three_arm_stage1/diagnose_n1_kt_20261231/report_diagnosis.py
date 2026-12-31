"""Read completed audited runs only; no calibration or model feedback."""
from pathlib import Path
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
from fractions import Fraction as F
import csv,gzip,json,os,subprocess
from collections import defaultdict
H=Path(__file__).resolve().parent
names=list(json.loads((H/'workfamily_settings.json').read_text())['grid'])
def openrun(n,file):
 p=H/'runs'/n/file
 return p.open() if p.exists() else gzip.open(str(p)+'.gz','rt')
def rows(n,file):
 with openrun(n,file) as f:return list(csv.DictReader(f))
def load(n,file):
 with openrun(n,file) as f:return json.load(f)
def write(file,records):
 assert records,file
 with (H/file).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
def whole(x):return int(D(x).to_integral_value(rounding=ROUND_HALF_UP))
def dc(x):return D(x) if '/' not in str(x) else D(F(x).numerator)/D(F(x).denominator)
def summary(n):
 r=rows(n,'bundle_yearly.csv');end=r[-1];assert int(end['year'])==2226 and len(r)==201
 return end,rows(n,'progress_yearly.csv')
def index(n,file):
 return {(int(r['year']),r['body']):r for r in rows(n,file)}
controls=[]
site_support=[]
for n in names:
 b=load(n,'bundle_checks.json');t=load(n,'trade_checks.json');g=load(n,'growth_checks.json');m=load(n,'market_checks.json');c=load(n,'ceres_equivalence.json')
 assert b['global_money_zero'] and b['body_money_zero'] and b['population_nonzero']==0 and b['missing_decisions']==0 and b['hidden_field_rejected']
 assert t['money_exact'] and t['local_payroll_exact'] and t['inventory_exact'] and t['funded_orders_exact']
 assert c['ordered_zero_tolerance'] and c['transaction_counts']==[8798,8798] and c['event_count']==290
 assert g['body_money_nonzero']==g['nonzero_kernel_callbacks']==m['shared_account_residuals']==0
 i=load(n,'input_identity.json');assert i['database_sha256_before']=='e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde'
 log=(H/(n+'.log')).read_text()
 assert 'DB_AFTER' in log and i['database_sha256_before'] in log.split('DB_AFTER')[-1][:200]
 # Check site/service support independently of the inherited local and
 # institutional payroll audits, including WF-off P1. .004 is the
 # N1 site reference job rate, not the actual local needs wage.
 br=rows(n,'local_body_year.csv')
 zero=below=0;unbacked=F(0)
 for row in br:
  j=F(row['site_jobs'])+F(row['inherited_service_jobs']);cash=F(row['site_wages'])
  if j and not cash:zero+=1
  if j*F('.004')>cash:
   below+=1;unbacked+=j-cash/F('.004')
 site_support.append(dict(run=n,site_service_body_years_with_jobs_and_zero_payroll=zero,site_service_body_years_below_WF_reference_rate=below,site_service_job_years_below_WF_reference_rate=whole(D(unbacked.numerator)/D(unbacked.denominator)),disposition='FAIL - zero paid site/service slots' if zero else ('BELOW WF REFERENCE - inherited capacity-based slots' if below else 'PASS')))
 controls.append(dict(run=n,population='PASS',body_money='PASS',global_money='PASS',local_and_institutional_payroll_audits='PASS',site_service_paid_slots='FAIL' if zero else 'PASS',site_service_WF_reference_rate='BELOW' if below else 'PASS',inventory='PASS',funded_orders='PASS',decision_provenance='PASS',hidden_injection='REJECTED',ceres_transactions=8798,ceres_events=290,database_before_after='MATCH'))
assert all(load('P0','bundle_exact_gate_N1.json').values())
write('controls.csv',controls)
write('site_payroll_support.csv',site_support)
base=index('P0','local_body_year.csv')
fields=['residents','site_jobs','inherited_service_jobs','local_jobs','housing_capacity','founders','births','deaths','departures','site_wages','local_wages','household_spending','household_balance','investment_balance','supplier_balance','construction_balance','money_in','money_out']
p0end,_=summary('P0');p0=dc(p0end['residents'])
effects=['N1 exact','WF off (dependent spin inert)','LIVING off','OUTPOST off','FOOD off','RADIATION off','LOCAL_BUILD off','GENERATIONS off','worker_to_family=0','family_workforce_fraction=1','five explicit WF annual per-person dials ×0.1']
attribution=[]
for n,effect in zip(names,effects):
 end,pr=summary(n);other=index(n,'local_body_year.csv');assert set(base)==set(other) and len(base)==90*201
 dif_pop=next((y for y,b in sorted(base) if F(base[y,b]['residents'])!=F(other[y,b]['residents'])),None)
 dif_any=next((y for y,b in sorted(base) if any(F(base[y,b][k])!=F(other[y,b][k]) for k in fields)),None)
 res=dc(end['residents'])
 attribution.append(dict(run=n,effect=effect,residents=whole(res),occupied=end['bodies_with_residents'],change_vs_P0=whole(res-p0),first_population_departure=dif_pop if dif_pop is not None else 'NONE',first_observed_economic_or_population_departure=dif_any if dif_any is not None else 'NONE',peak_rss_kib=max(int(x['peak_rss_kib']) for x in pr)))
write('attribution.csv',attribution)
wf=index('P0','workfamily_body_year.csv')
top=[b for b,_ in sorted([(b,D(r['residents'])) for (y,b),r in wf.items() if y==2100],key=lambda kv:(-kv[1],kv[0]))[:10]]
# Distinguish blocked conditional opportunities from an unobserved applicant pool.
# Sequential losses are comparable within each entry stage, not across stages.
with localcontext() as ctx:
 ctx.prec=80
 flow=[]
 for y in range(2030,2101):
  for b in top:
   r=wf[y,b];v=lambda k:D(r[k]);num=lambda k:whole(v(k))
   d=dict(year=y,body=b)
   for k in ['residents','workers','native_families','spin_families','founders_requested','founders','arrivals','worker_arrivals','native_family_arrivals','spin_family_arrivals','departures','births','deaths','worker_to_native_family','worker_to_spin_family','paid_jobs','workforce','job_room','native_room','spin_room','worker_vacancies_pre','worker_room_pre','family_native_job_room_pre','family_native_room_pre','family_spin_job_room_pre','family_spin_room_pre','transition_budget']:
    d[k]=num(k)
   resp=v('arrival_response');pull=v('travel_pull')
   d['travel_pull']=str(pull);d['worker_pay_covers_living']=r['worker_pay_covers_living'];d['family_pay_covers_native']=r['family_pay_covers_native'];d['family_pay_covers_spin']=r['family_pay_covers_spin']
   request=v('founders_requested');fjob=min(request,v('founder_jobs_room'));froom=min(fjob,v('founder_housing_room'))
   d.update(founders_blocked_jobs=whole(request-fjob),founders_blocked_housing=whole(fjob-froom),founders_blocked_wage=whole(froom if r['worker_pay_covers_living']=='False' else 0))
   worker_j=v('worker_vacancies_pre')*resp;worker_h=min(v('worker_vacancies_pre'),v('worker_room_pre'))*resp
   worker_w=worker_h if r['worker_pay_covers_living']=='True' else D(0)
   d.update(worker_blocked_housing=whole(worker_j-worker_h),worker_blocked_wage=whole(worker_h-worker_w),worker_blocked_travel=whole(worker_w*(1-pull)))
   for stock in ('native','spin'):
    j=v('family_'+stock+'_job_room_pre');room=v('family_'+stock+'_room_pre');savings=v('family_'+stock+'_savings_pre');cost=v(stock+'_home_cost')
    capacity=min(j,room);income=capacity if r['family_pay_covers_'+stock]=='True' else D(0)
    funded=min(income,savings/cost) if cost>0 else income
    d.update({f'family_{stock}_blocked_housing':whole((j-capacity)*resp),f'family_{stock}_blocked_wage':whole((capacity-income)*resp),f'family_{stock}_blocked_savings':whole((income-funded)*resp),f'family_{stock}_blocked_travel':whole(funded*resp*(1-pull))})
    d[f'family_{stock}_stage_no_jobs']=j==0
   for k in ['wage_per_job','family_earnings_per_person','native_living_cost','spin_living_cost','native_home_cost','spin_home_cost','family_savings_open','transition_native_disposable','transition_spin_disposable','housing_paid','living_local_due','living_import_due','living_import_paid']:d[k]=r[k]
   flow.append(d)
 write('top10_annual_flows.csv',flow)
 # Fixed bodies, both years; three largest at 2040.
 chosen=[b for b,_ in sorted([(b,D(r['residents'])) for (y,b),r in wf.items() if y==2040],key=lambda kv:(-kv[1],kv[0]))[:3]]
 worked=[]
 for y in (2040,2060):
  for b in chosen:
   r=wf[y,b]
   worked.append(dict(year=y,body=b,residents=whole(r['residents']),paid_jobs=whole(r['paid_jobs']),wage_per_job=r['wage_per_job'],family_earnings_per_person=r['family_earnings_per_person'],native_home_cost=r['native_home_cost'],spin_home_cost=r['spin_home_cost'],base_living_cost=r['base_living_cost'],native_living_cost=r['native_living_cost'],spin_living_cost=r['spin_living_cost'],family_savings_open=r['family_savings_open'],worker_eligible=r['worker_pay_covers_living'],family_native_eligible=r['family_pay_covers_native'],family_spin_eligible=r['family_pay_covers_spin']))
 write('affordability_worked.csv',worked)
 totals=[]
 for year in range(2027,2227):
  yr=[r for (y,b),r in wf.items() if y==year]
  d=dict(year=year)
  for k in ['residents','workers','native_families','spin_families','founders','arrivals','departures','births','deaths','worker_to_native_family','worker_to_spin_family','paid_jobs','job_room','native_room','spin_room']:
   d[k]=whole(sum(D(r[k]) for r in yr))
  for k in ['housing_paid','living_local_due','living_import_due','living_import_paid']:d[k]=str(sum(D(r[k]) for r in yr))
  for k in ['worker_pay_covers_living','family_pay_covers_native','family_pay_covers_spin']:d[k+'_bodies']=sum(r[k]=='True' for r in yr)
  totals.append(d)
 write('N1_system_annual.csv',totals)
 t=load('P0','trade_records.json')
 kinds=defaultdict(lambda:defaultdict(D))
 for r in t['sales']:
  kind=r['order_id'].split(':')[1]
  for k in ['value','freight','total','quantity']:kinds[kind][k]+=D(r[k])
 trade=[dict(kind=k,**{v:str(d[v]) for v in ['value','freight','total','quantity']}) for k,d in sorted(kinds.items())]
 write('trade_cost_flows.csv',trade)
 money={k:sum(D(r[k]) for r in wf.values()) for k in ['housing_paid','living_local_due','living_import_due','living_import_paid']}
 report=['# Bundle 12 — N1 collapse diagnosis','', 'All 90 bodies, all 20 sponsors, inclusive 2026–2226 clock. M7 remains the accepted baseline. No compensating changes, caps, tuning or canon feedback.','', '## Attribution','', '| Run | Rule changed | 2226 residents | Occupied | Change vs P0 | First population divergence | First observed economic or population divergence | Peak RSS KiB |','|---|---|---:|---:|---:|---|---|---:|']
 for r in attribution:report.append(f"|{r['run']}|{r['effect']}|{r['residents']:,}|{r['occupied']}|{r['change_vs_P0']:+,}|{r['first_population_departure']}|{r['first_observed_economic_or_population_departure']}|{r['peak_rss_kib']:,}|")
 report+=['','Divergence is exact body-year comparison (no rounding before comparison). First economic departure examines population, jobs, native+spin housing, demographic flows, wages, household spending, owned account balances and boundary money flows; other unreported internal changes may precede it. Effects are conditional single-factor ablations and not additive.']
 # Interpret using actual largest changes, not calibration.
 ranked=sorted(attribution[1:],key=lambda x:abs(x['change_vs_P0']),reverse=True)
 report+=['',f"Strongest observed differences: {ranked[0]['run']} ({ranked[0]['effect']}, {ranked[0]['change_vs_P0']:+,} residents), {ranked[1]['run']} ({ranked[1]['effect']}, {ranked[1]['change_vs_P0']:+,}), {ranked[2]['run']} ({ranked[2]['effect']}, {ranked[2]['change_vs_P0']:+,}). No new baseline selected.",'','## Actual P0 flow evidence','',f"Top ten by 2100 population: {', '.join(top)}. See top10_annual_flows.csv for all 710 body-year rows (2030–2100), explicit calculation-stage vacancies, housing, migration, transitions, births/deaths and conditional blocked opportunities. These are not measured applicant counts; no applicant pool exists. Job-limited opportunity is the starting denominator, so a no-jobs flag rather than an invented rejection count is used. Housing then income then savings then travel are sequential, disjoint losses within a single family stage, not summable across worker/native/spin alternatives. Founder losses use jobs then housing then wage. Whole-person display may differ by one due to rounding. Raw diagnostics retain decimals.",'','| Year | Residents | Family residents | Arrivals | Births | Deaths | Transitions | Paid jobs | Vacancies | Native room | Bodies with affordable native family income |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
 for r in totals:
  if r['year'] in (2030,2040,2050,2060,2070,2080,2090,2100,2226):
   report.append(f"|{r['year']}|{r['residents']:,}|{r['native_families']+r['spin_families']:,}|{r['arrivals']:,}|{r['births']:,}|{r['deaths']:,}|{r['worker_to_native_family']+r['worker_to_spin_family']:,}|{r['paid_jobs']:,}|{r['job_room']:,}|{r['native_room']:,}|{r['family_pay_covers_native_bodies']}|")
 report+=['','### Fixed three-body affordability examples (model currency; annual wages/living, housing per place)','', '|Year|Body|Residents|Wage/job|Family earnings/person|Native housing|Spin housing|Native annual living|Family native eligible|','|---|---|---:|---:|---:|---:|---:|---:|---|']
 for r in worked:report.append(f"|{r['year']}|{r['body']}|{r['residents']:,}|{D(r['wage_per_job']):.9f}|{D(r['family_earnings_per_person']):.9f}|{D(r['native_home_cost']):.9f}|{D(r['spin_home_cost']):.9f}|{D(r['native_living_cost']):.9f}|{r['family_native_eligible']}|")
 report+=['','### Money flows (2027–2226, model currency)', '',f"Family home payments to own settlement investment accounts: {money['housing_paid']:.9f}. Additional local life-support demand (not necessarily purchased): {money['living_local_due']:.9f}. Living import budget due: {money['living_import_due']:.9f}; actual paid: {money['living_import_paid']:.9f}. Freight and supplier revenue by order kind are in trade_cost_flows.csv. No unexplained money loss was found in exact audits. Local and institutional payroll audits are exact; see additional site/service paid-slot and reference-rate checks below. Demand/affordability, account allocation and reduced job availability are behavioral constraints, not residuals.",'','## Controls','', 'P0 exact N1 comparison: '+str(len(load('P0','bundle_exact_gate_N1.json')))+' retained artifacts, PASS. Every completed run: exact local/institutional payroll, population, body/global money, inventory and funded orders, decision provenance, hidden-field rejection, Ceres equivalence 8,798 transactions and 290 events, database hash before/after. See controls.csv. Additional site/service checks are in site_payroll_support.csv, including any explicit failures or slots below N1 reference rate. WF OFF restores inherited capacity-based job counting, rather than silently clipping P1. Prior S0 residuals remain FAIL — inherited (S0 is not part of this experimental grid).','', '## Interrupted runs','']
 for r in site_support:
  if r['disposition']!='PASS':report.insert(-2,f"{r['run']}: {r['disposition']}; {r['site_service_body_years_with_jobs_and_zero_payroll']} body-years with slots but zero site payroll, {r['site_service_body_years_below_WF_reference_rate']} below the .004 N1 reference rate. This is not accepted as a clean paid-jobs control.")
 log=(H/'diagnosis-supervisor.log').read_text()
 report += [x for x in log.splitlines() if x.startswith('WORKER ')] or ['None recorded.']
 report += ['', '## Read-only prior-source diagnosis','', (H/'READ_ONLY_DIAGNOSIS.md').read_text()]
 (H/'REPORT.md').write_text('\n'.join(report)+'\n')
print('Bundle 12 report complete',flush=True)

