
from pathlib import Path
import csv,gzip,json,hashlib,struct
from collections import defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
H=Path(__file__).resolve().parent
ROOT=H/'runs'
CFG=json.loads((H/'local_demand_settings.json').read_text())
SET=json.loads((H/'moneyloop_settings.json').read_text())
NAMES=list(SET['grid'])
NEEDS={x['need']:x for x in CFG['local_demand']['needs']}
Q=F(CFG['local_demand']['currency_quantum']['value'])
def load(p):
    if p.exists():
        with p.open(newline='') as f:return list(csv.DictReader(f))
    with gzip.open(str(p)+'.gz','rt',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
    assert rows
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def dec(v):
    v=F(v)
    with localcontext() as c:
        c.prec=80
        return str(D(v.numerator)/D(v.denominator))
def money(x):return F(x)
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def disk_record(n,d):
    files=[f for f in d.rglob('*') if f.is_file()]
    final=sum(f.stat().st_blocks*512 for f in files)
    extra=dup=0
    for f in d.iterdir():
        if f.name.endswith(('.csv.gz','.json.gz')) and f.name!='bundle_ledger.csv.gz':
            with f.open('rb') as h:h.seek(-4,2);raw=struct.unpack('<I',h.read(4))[0]
            extra+=max(0,raw-f.stat().st_size);dup=max(dup,f.stat().st_size)
    old=sum(int(r['bytes']) for r in load(d/'audited_raw_manifest.csv') if r['retained']=='False')
    return dict(run=n,final_allocated_bytes=final,estimated_peak_bytes=final+extra+dup+old,peak_measured=False,private_history_bytes=sum(f.stat().st_blocks*512 for f in files if 'private_history' in f.parts))
pay_summ=[];exceptions=[];decades=[];idle=[];profit=[];disk=[];quote=[];totals={}
quotes=json.loads((H/'propulsion_quotes.json').read_text())
oldquotes=json.loads((H.parent/'capital_kt_20261229'/'propulsion_quotes.json').read_text())
base_quote_sha=json.loads((ROOT/'H0'/'input_identity.json').read_text())['growth3_sources']['propulsion_quotes.json']
assert digest(H/'propulsion_quotes.json')==base_quote_sha
assert digest(H.parent/'capital_kt_20261229'/'propulsion_quotes.json')==base_quote_sha
audit_fields=['run','year','body','retail_jobs','retail_payroll_due_exact','retail_payroll_actual_exact','construction_jobs','construction_payroll_exact','unpaid_payroll_exact','unpaid_job_equivalents_exact','status']
archive=ROOT.resolve().parent
with gzip.open(archive/'payroll_body_year_audit.csv.gz','wt',newline='') as audit:
    writer=csv.DictWriter(audit,fieldnames=audit_fields);writer.writeheader()
    for n in NAMES:
        d=ROOT/n
        assert json.loads((d/'COMPACT_DONE.json').read_text())['audited']
        ident=json.loads((d/'input_identity.json').read_text())
        spec=ident['settings'];assert not spec['capital_bundle']['LR'] and spec['growth3']['T']
        assert ident['growth3_sources']['propulsion_quotes.json']==base_quote_sha
        for b in ('MARS','THEMIS','DAVIDA'):
            q=quotes['2226'][b];assert q==oldquotes['2226'][b]
            with localcontext() as c:
                c.prec=80
                pull=(-D(json.loads((H/'physical_place_settings.json').read_text())['arrival_sensitivity'])*(D(q['departure_delta_v'])+D(q['arrival_delta_v']))/D(q['exhaust_velocity'])).exp()
            quote.append(dict(run=n,body=b,LR=False,propulsion_progress=True,quote_sha256=base_quote_sha,exhaust_velocity_km_s=q['exhaust_velocity'],arrival_pull=str(pull),match_H0=True))
        body=load(d/'local_body_year.csv');need=load(d/'local_need_year.csv');ledger=load(d/'bundle_ledger.csv')
        needmap=defaultdict(list)
        for x in need:needmap[x['year'],x['body']].append(x)
        led={(x['year'],x['body']):x for x in ledger}
        migr={(x['year'],x['body']):x for x in load(d/'migration_body_year.csv')}
        housing={(x['year'],x['body']):x for x in load(d/'housing_growth.csv')}
        annual=defaultdict(lambda:defaultdict(F));pops={};loss=F();miss=F();bad=0
        share=F(spec['supplier_wage_share'])
        for x in body:
            key=x['year'],x['body'];y=int(key[0]);b=key[1];r=led[key];rs=needmap[key]
            due=paid=jobs=unpaid_jobs=F()
            for z in rs:
                k=NEEDS[z['need']];rate=F(k['unit_price'])*share/F(k['jobs_per_used_capacity'])
                j=F(z['local_jobs']);expected=j*rate
                assert expected==F(z['spending'])*share
                actual=F(z.get('payroll_paid',str(Q*(expected//Q))))
                assert 0<=actual<=expected
                due+=expected;paid+=actual;jobs+=j;unpaid_jobs+=(expected-actual)/rate
            cp=F(x.get('construction_payroll','0'));cj=F(x.get('construction_jobs','0'))
            assert F(x['local_jobs'])==jobs+cj and F(x['local_wages'])==paid+cp
            assert cj==cp*F(SET['construction_jobs_per_currency'])
            gap=due-paid;loss+=gap;miss+=unpaid_jobs;bad+=bool(gap)
            row=dict(run=n,year=y,body=b,retail_jobs=dec(jobs),retail_payroll_due_exact=str(due),retail_payroll_actual_exact=str(paid),construction_jobs=dec(cj),construction_payroll_exact=str(cp),unpaid_payroll_exact=str(gap),unpaid_job_equivalents_exact=str(unpaid_jobs),status='FAIL - inherited denomination rounding' if gap and n=='H0' else ('FAIL' if gap else 'PASS'))
            writer.writerow(row)
            if gap:exceptions.append(row)
            if n!='H0':assert gap==unpaid_jobs==0,(n,key,gap,unpaid_jobs)
            a=annual[y]
            for k in ['supplier_balance','investment_balance','household_spending','profit_return','idle_release','residents']:
                a[k]+=F(x.get(k,'0'))
            if b not in ('MARS','CERES'):continue
            p=F(x['residents']);pops[y,b]=p
            if y%10 and y not in (2026,2226):continue
            m=migr[key];vac=F(m['vacancies']);room=F(m['housing_room']);jobroom=vac/F(spec['workforce_fraction']);arr=F(r['arrivals']);net=F(r['population_change']);h=housing.get(key,{})
            household_cash=any(F(z['delivered'])<min(F(z['demand']),F(z['capacity'])) for z in rs)
            housing_cash=bool(h and F(h['cost'])>F(h['investment_available']) and not F(h['paid']))
            capacity_cash=bool(int(x['local_projects_blocked']))
            binding='jobs' if not vac or jobroom<room else 'housing'
            if (binding=='jobs' and (household_cash or capacity_cash)) or (binding=='housing' and housing_cash):binding='cash'
            status='still growing' if arr>0 and net>0 else binding
            decades.append(dict(run=n,year=y,body=b,residents=round(p),annual_population_change=round(net),arrivals=round(arr),departures=round(F(r['departures'])),jobs=round(F(r['jobs'])),housing=round(F(r['housing'])),vacancies=round(vac),housing_room=round(room),status=status,binding_margin=binding,household_cash_shortfall=household_cash,capacity_cash_shortfall=capacity_cash,housing_cash_shortfall=housing_cash,investment_balance=x['investment_balance'],**{z['need']+'_delivered_percent':round(float(F(z['delivered'])/F(z['demand']))*100,6) if F(z['demand']) else '' for z in rs}))
        for y,a in sorted(annual.items()):
            if y%10==0 or y in (2026,2226):
                idle.append(dict(run=n,year=y,idle_supplier=dec(a['supplier_balance']),idle_investment=dec(a['investment_balance']),annual_current_profit_return=dec(a['profit_return']),annual_idle_release=dec(a['idle_release'])))
        direct=sum(a['profit_return'] for a in annual.values());release=sum(a['idle_release'] for a in annual.values());totals[n]=annual[2226]['residents']
        profit.append(dict(run=n,returned_current_profit=dec(direct),released_opening_balance=dec(release),total_return=dec(direct+release),release_share_percent=round(float(release/(direct+release))*100,5) if direct+release else 0,idle_supplier_2226=dec(annual[2226]['supplier_balance']),idle_investment_2226=dec(annual[2226]['investment_balance'])))
        pay_summ.append(dict(run=n,body_years=len(body),body_years_with_unpaid_payroll=bad,unpaid_payroll_exact=str(loss),unpaid_job_equivalents_exact=str(miss),status='FAIL - inherited denomination rounding' if bad and n=='H0' else 'PASS'))
        disk.append(disk_record(n,d))
        print('ADDENDUM_AUDIT',n,'payroll body-years with residual',bad,flush=True)
for r in decades:
    prior=[x for x in decades if x['run']==r['run'] and x['body']==r['body'] and x['year']<r['year']]
    r['change_since_previous_snapshot']=r['residents']-max(prior,key=lambda x:x['year'])['residents'] if prior else 0
write(H/'payroll_audit_summary.csv',pay_summ)
write(H/'payroll_exceptions.csv',exceptions)
write(H/'mars_ceres_decades.csv',decades)
write(H/'idle_money_decades.csv',idle)
write(H/'profit_return_attribution.csv',profit)
write(H/'quote_controls.csv',quote)
write(H/'disk_usage.csv',disk)
parts={x['run']:x for x in profit}
gain=(totals['L1']-totals['H0'])/(totals['L3']-totals['H0'])
lines=['','## Requested final confirmations','',
'All ten runs: LR OFF, propulsion progress ON. Identical SHA256 for the complete quote table in each run and committed H0. Mars, Themis and Davida have the same 2226 exhaust velocity and arrival pull as H0; see quote_controls.csv. Bundle 8 J2, J4, J5 and J6 are compromised by the LR quote defect; do not use them as learning-curve evidence.',
'','Idle supplier AND investment balances by decade: idle_money_decades.csv. All annual values remain in idle_supplier_yearly.csv.',
'','Payroll: payroll_audit_summary.csv reports counts and exact residuals; payroll_exceptions.csv lists every nonzero body-year. Full body-year audit retained with raw runs outside Git. H0 is preserved exactly, including inherited denomination rounding; new active runs require exact equality.',
'','Mars and Ceres: mars_ceres_decades.csv gives population, decadal changes, employment, housing, cash flags and all four needs delivery percentages. Status is still growing if arrivals and annual net growth are positive; binding margin records the limiting jobs/housing/cash condition independently. No positive arrivals is not necessarily zero natural increase.',
'', '### Profit return versus idle release','', '| Run | Current profit returned | Opening balance released | Total returned | 2226 idle supplier |','|---|---:|---:|---:|---:|']
for n in ['L1','L2','L3']:
    r=parts[n];lines.append('|'+n+'|'+ '|'.join(f"{float(r[k]):,.2f}" for k in ('returned_current_profit','released_opening_balance','total_return','idle_supplier_2226'))+'|')
lines+=['',f'A 0.8 captured {float(gain)*100:.2f}% of the A 1.0 population increase above H0. The release is 5% of each opening supplier account, including previously retained profits within the run, not an inherited H0 end balance. Direct and released cash flows are separately measured; causal population contributions cannot be separated without additional runs holding one dial off. Cumulative flows count recirculation, not net new wealth.','',
'Disk: disk_usage.csv reports actual final allocated size and conservative reconstructed peak, not measured peak. Raw public outputs remain on the VM under /home/ubuntu/LOOM-output/bundle9-moneyloop-20261230. No raw run was transferred off the VM. Before any future off-VM relocation, restore and verify hashes; no deletion authorized.','']
p=H/'REPORT.md'
s=p.read_text()
if '## Requested final confirmations' not in s:p.write_text(s+'\n'.join(lines))
print('ADDENDUM_COMPLETE',flush=True)

