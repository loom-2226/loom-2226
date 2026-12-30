
from pathlib import Path
import csv,gzip,json,hashlib
from collections import defaultdict,Counter
from fractions import Fraction as F
from decimal import Decimal as D
H=Path(__file__).resolve().parent
S=json.loads((H/'moneyloop_settings.json').read_text())
CFG=json.loads((H/'local_demand_settings.json').read_text())
needs={r['need']:r for r in CFG['local_demand']['needs']}
runs=list(S['grid'])
def rows(p):
    if p.exists():
        with p.open(newline='') as f:return list(csv.DictReader(f))
    with gzip.open(str(p)+'.gz','rt',newline='') as f:return list(csv.DictReader(f))
def out(name,rs):
    assert rs
    with (H/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def dec(x):return str(D(x.numerator)/D(x.denominator))
def pct(a,b):return round(float(a/b)*100,5) if b else ''
summ=[];chart=[];top=[];mars=[];idle=[];binding=[];payroll_audit=[];checks={}
for n in runs:
    d=H/'runs'/n
    assert json.loads((d/'COMPACT_DONE.json').read_text())['audited']
    ck=json.loads((d/'bundle_checks.json').read_text())
    assert ck['global_money_zero'] and ck['body_money_zero'] and not ck['population_nonzero'] and not ck['missing_decisions']
    if n=='H0':
        assert all(json.loads((d/'bundle_exact_gate_G7.json').read_text()).values())
    body=rows(d/'local_body_year.csv');need=rows(d/'local_need_year.csv');ledger=rows(d/'bundle_ledger.csv');migr=rows(d/'migration_body_year.csv')
    bn={(r['year'],r['body']):r for r in body};nn=defaultdict(list)
    for r in need:nn[r['year'],r['body']].append(r)
    mm={(r['year'],r['body']):r for r in migr}
    hg={(r['year'],r['body']):r for r in rows(d/'housing_growth.csv')}
    quant=F(CFG['local_demand']['currency_quantum']['value'])
    share=F(next(r['supplier_wage_share'] for r in CFG['step6']['runs'] if r['name']==n))
    active=n!='H0'
    annual=defaultdict(lambda:defaultdict(F));unpaid=0;gap_total=F()
    for r in ledger:
        key=r['year'],r['body'];b=bn[key];rr=nn[key];p=F(r['residents']);a=annual[int(r['year'])]
        assert F(b['money_residual'])==0
        expected=F();net=F();retail_jobs=F()
        for x in rr:
            cfg=needs[x['need']];jobs=F(x['local_jobs']);paid=F(x['spending']);wage=F(cfg['unit_price'])*share/F(cfg['jobs_per_used_capacity'])
            assert jobs==F(x['delivered'])*F(cfg['jobs_per_used_capacity']) and F(x['delivered'])*F(cfg['unit_price'])==paid
            due=jobs*wage;assert due==paid*share
            actual=F(x.get('payroll_paid',str(quant*(due//quant))))
            assert actual==quant*(due//quant)
            if active:assert actual==due,(n,key,x['need'],actual,due)
            expected+=due;net+=actual;retail_jobs+=jobs
        cpay=F(b.get('construction_payroll','0'));cjobs=F(b.get('construction_jobs','0'))
        assert cjobs==cpay*F(S['construction_jobs_per_currency'])
        assert F(b['local_wages'])==net+cpay,(n,key,b['local_wages'],net+cpay)
        assert F(b['local_jobs'])==retail_jobs+cjobs
        residual=expected-net
        if residual:unpaid+=1;gap_total+=residual
        if active:assert residual==0
        assert F(b['local_jobs'])==F(r['local_jobs'])
        a['residents']+=p;a['occupied']+=int(p>=1);a['supplier']+=F(b['supplier_balance']);a['investment']+=F(b['investment_balance']);a['spending']+=F(b['household_spending']);a['payroll']+=F(b['local_wages']);a['profit']+=F(b.get('profit_return','0'));a['release']+=F(b.get('idle_release','0'));a['construction']+=cpay
        chart.append(dict(run=n,year=r['year'],body=r['body'],residents=round(p),jobs=round(F(r['jobs'])),housing=round(F(r['housing'])),arrivals=round(F(r['arrivals'])),departures=round(F(r['departures']))))
        if r['body']=='MARS' and (int(r['year'])%10==0 or r['year']=='2226'):
            mars.append(dict(run=n,year=r['year'],residents=round(p),**{x['need']+'_percent':pct(F(x['delivered']),F(x['demand'])) for x in rr}))
        if r['year']=='2226':
            m=mm[key];vac=F(m['vacancies']);room=F(m['housing_room']);job_room=vac/F('0.5')
            household_cash=any(F(x['delivered'])<min(F(x['demand']),F(x['capacity'])) for x in rr)
            h=hg.get(key,{});housing_cash=bool(h and F(h['cost'])>F(h['investment_available']) and not F(h['paid']))
            capacity_cash=bool(int(b['local_projects_blocked']))
            cash_flag=household_cash or housing_cash or capacity_cash
            reason='jobs' if not vac else ('housing' if room<=job_room else 'jobs')
            if (reason=='jobs' and (household_cash or capacity_cash)) or (reason=='housing' and housing_cash):reason='cash'
            binding.append(dict(run=n,body=r['body'],residents=round(p),jobs=round(F(r['jobs'])),housing=round(F(r['housing'])),vacancies=round(vac),housing_room=round(room),constraint=reason,cash_shortfall=cash_flag,household_cash=household_cash,housing_cash=housing_cash,capacity_cash=capacity_cash,investment_balance=b['investment_balance'],capacity_cash_blocks=b['local_projects_blocked']))
    final=annual[2226]
    summ.append(dict(run=n,residents=round(final['residents']),occupied=int(final['occupied']),supplier_idle=dec(final['supplier']),local_spending=dec(final['spending']),local_payroll=dec(final['payroll']),investment_idle=dec(final['investment']),profit_return_total=dec(sum(x['profit'] for x in annual.values())),idle_release_total=dec(sum(x['release'] for x in annual.values())),construction_payroll_total=dec(sum(x['construction'] for x in annual.values()))))
    for y,a in sorted(annual.items()):
        idle.append(dict(run=n,year=y,idle_supplier=dec(a['supplier']),investment_balance=dec(a['investment']),local_spending=dec(a['spending']),local_payroll=dec(a['payroll']),profit_return=dec(a['profit']),idle_release=dec(a['release']),construction_payroll=dec(a['construction'])))
    fs=sorted((r for r in ledger if r['year']=='2226'),key=lambda r:(-F(r['residents']),r['body']))
    top.extend(dict(run=n,rank=i,body=r['body'],residents=round(F(r['residents']))) for i,r in enumerate(fs,1) if i<=15 or r['body'] in ('MARS','CERES'))
    payroll_audit.append(dict(run=n,body_years=len(body),nonzero_exact_payroll_residual_body_years=unpaid,exact_residual=str(gap_total),result='FAIL - inherited currency rounding' if unpaid else 'PASS'))
    checks[n]=ck
    print('REPORT_AUDIT',n,unpaid,str(gap_total),flush=True)
base=summ[0]['residents']
for r in summ:r.update(added_vs_H0=r['residents']-base)
out('summary.csv',summ);out('chart_ready.csv',chart);out('top15_plus_mars_ceres.csv',top);out('mars_delivery_decades.csv',mars);out('idle_supplier_yearly.csv',idle);out('binding_2226.csv',binding);out('payroll_checks.csv',payroll_audit)
v={r['run']:r['residents'] for r in summ}
effects={'A90':v['L2']-base,'B':v['L4']-base,'C':v['L5']-base,'A90+B interaction':v['L6']-v['L2']-v['L4']+base,'A90+C interaction':v['L7']-v['L2']-v['L5']+base,'A90+B+C total interaction':v['L8']-v['L2']-v['L4']-v['L5']+2*base,'A100+B+C total interaction':v['L9']-v['L3']-v['L4']-v['L5']+2*base}
out('attribution.csv',[dict(effect=k,residents_added=a) for k,a in effects.items()])
expected='e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde'
db=H.parents[4]/'data'/'LOOM_2226.sqlite3'
with db.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
assert actual==expected
(H/'database_hashes.json').write_text(json.dumps(dict(before=expected,after=actual))+'\n')
(H/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
lines=['# Bundle 9 — close the money loop','','All 90 bodies and 20 sponsors, 2026–2226; H0 control. Old AG, LR, WP off. All values PLACEHOLDER.','', '| Run | Residents | Occupied | Added vs H0 | Idle supplier money |','|---|---:|---:|---:|---:|']
for r in summ:lines.append('|{run}|{residents:,}|{occupied}|{added_vs_H0:,}|{supplier_idle}|'.format(**r))
lines+=['','A pays part of current supplier profit and releases 5% of the opening supplier balance after that year’s local purchases; returns are household income, not imputed jobs. B makes intended nonlocal share = 0.2/(1+opening residents/1000); unfulfilled local purchases still leak outside. C allocates 25% of actual physical housing/capacity construction receipts to local payroll, distinct from LC material purchases (25% separately); construction rate is 1500 jobs per currency, equal to the food needs-table wage rate. Existing local needs-table jobs keep their rates. Active runs transact only sale denominations that support exact half-wages. H0 remains unchanged and inherited fractional currency rounding is explicitly reported, not tolerated. See payroll_checks.csv.','',
'## Prior model questions',
'Q1. H0 investment 37,769; Mercury 20,253 and Venus 14,434 (92%). Both have housing occupancy about 65–66%, below 70% trigger. Their installed/pending capacity covers all modeled needs. Local investment is earmarked for positive capacity gaps or occupied housing growth; it cannot buy consumer goods or create demand. 2226 investment in capacity 3.57 system-wide. capital/local_demand.py:116–125,171–186,324–337.',
'Q2. J1 6,986,927 to J4 1,033,719. LR replaces annual propulsion-adjusted quote rows with copies of 2026 rows and scales price only, leaving exhaust velocity fixed (capital/capital.py:33–46, growth3.py:54–67, physical_place.py:9–19). Mars pull 0.245 vs 0.825 in 2226; Themis 0.099 vs 0.729. WP divides job equivalents by increased wage (local_demand.py:315–317,347–350; capital.py:47–54), reducing vacancies. Mars J4 wage 0.008178 vs 0.004 start. J1 2226 local jobs 19.35M and payroll 1,745.88; J4 787,348 and 326.12. Separate LR and WP runs on H0 exist, but no AG+LR or AG+WP controls: their conditional individual contributions cannot be isolated.',
'Q3. Earth commodity buyer is the only general market buyer (simple_market.py:16,25–45,83–92). PR recycles transport receipts to active volatile producers (demand.py:104–109). LC purchases same-body metals/silicates from active mines from housing cash (demand.py:111–133); there is no inter-settlement market order, freight route or general offworld buyer. Local needs are separate service capacity; required imports are not traded goods.',
'', 'Raw public runs retained outside Git at /home/ubuntu/LOOM-output/bundle9-moneyloop-20261230. Preserve PR #427 unmerged; a later slim branch from its base should copy code, authored inputs, reports and summaries only, with versioned raw-run archives and SHA256 manifest. A later deletion commit alone does not shrink existing Git history. No existing run artifacts deleted.', '']
(H/'REPORT.md').write_text('\n'.join(lines))
print('REPORT_COMPLETE',flush=True)

