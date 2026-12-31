"""After all six audited runs only. Public summaries, not raw histories."""
from audit_growth import load,H,write,show
from fractions import Fraction as F
from collections import defaultdict,Counter
import json,hashlib
S=json.loads((H/'trade_settings.json').read_text())
names=list(S['grid'])
for n in names:
 d=H/'runs'/n
 assert load(d,'COMPACT_DONE.json')['audited'] and all(load(d,'trade_checks.json')[k] for k in ('local_payroll_exact','money_exact','inventory_exact','funded_orders_exact'))
def load_run(n):
 d=H/'runs'/n
 return {'body':load(d,'local_body_year.csv'),'migration':load(d,'migration_body_year.csv'),'ledger':load(d,'bundle_ledger.csv'),'trade':load(d,'trade_records.json') if any(S['grid'][n][x] for x in ('TR','SI')) else {'sales':[],'orders':[],'investments':[],'rent':[],'returns':[]}}
assert all(load(H/'runs'/'M0','bundle_exact_gate_L9.json').values())
chart=[];summary=[];top=[];decades=[];idle=[];limits=[];invest=[];routes=[];mars=[];attribution=[]
final={};investment_totals=[];order_years=[];stock_years=[];induced=[]
for n in names:
 b=load_run(n);rows=b['body'];mig={(r['year'],r['body']):r for r in b['migration']}
 led={(r['year'],r['body']):r for r in b['ledger']};by=defaultdict(list)
 for r in rows:
  by[int(r['year'])].append(r);x=led[r['year'],r['body']]
  chart.append(dict(run=n,year=r['year'],body=r['body'],residents=round(F(r['residents'])),jobs=round(F(x['jobs'])),housing=round(F(r['housing_capacity'])),arrivals=round(F(x['arrivals'])),departures=round(F(x['departures']))))
  if r['body'] in ('MARS','CERES') and (int(r['year'])%10==0 or r['year'] in ('2026','2226')):
   decades.append(dict(run=n,year=r['year'],body=r['body'],residents=round(F(r['residents'])),jobs=round(F(x['jobs'])),housing=round(F(r['housing_capacity'])),arrivals=round(F(x['arrivals'])),idle_investment=r['investment_balance']))
 assert len(by)==201 and all(len(v)==90 for v in by.values())
 for y,yr in sorted(by.items()):
  if y%10==0 or y in (2026,2226):idle.append(dict(run=n,year=y,supplier=show(sum(F(r['supplier_balance']) for r in yr)),investment=show(sum(F(r['investment_balance']) for r in yr))))
 last=by[2226];pop=sum(F(r['residents']) for r in last);final[n]={r['body']:F(r['residents']) for r in last}
 mercury=final[n]['MERCURY']; summary.append(dict(run=n,residents=round(pop),occupied=sum(F(r['residents'])>=1 for r in last),mercury=round(mercury),mercury_share=float(mercury/pop) if pop else 0))
 for i,r in enumerate(sorted(last,key=lambda r:(-F(r['residents']),r['body']))[:15],1):
  top.append(dict(run=n,rank=i,body=r['body'],residents=round(F(r['residents']))))
 for r in last:
  m=mig['2226',r['body']]
  reasons=[]
  if not F(m['vacancies']):reasons.append('jobs')
  if F(m['housing_room'])<=0 or m['housing_limited']=='True':reasons.append('housing')
  if int(r['local_projects_blocked']) or int(r['blocked_sites']):reasons.append('cash')
  limits.append(dict(run=n,body=r['body'],residents=round(F(r['residents'])),binding=';'.join(reasons) or 'still growing / no listed blocker',job_vacancies=m['vacancies'],housing_room=m['housing_room'],investment_balance=r['investment_balance']))
 tr=b['trade'];flows=defaultdict(Counter)
 orders=defaultdict(Counter);stocks=defaultdict(Counter)
 for x in tr['orders']:
  k=x['year'],x['family'],x['kind']
  for f in ('initial_requested','requested','bought','unfilled','budget','spent','unspent'):orders[k][f]+=F(x[f])
 for x in tr['sales']:
  k=x['year'],x['family']
  for f in ('old_stock','new_output','quantity'):stocks[k][f]+=F(x[f])
 for y in range(2026,2227):
  for family in S['household_families']:
   for kind in ('HOUSEHOLD','CONSTRUCTION'):
    a=orders[y,family,kind]
    order_years.append(dict(run=n,year=y,family=family,kind=kind,**{f:show(a[f]) for f in ('initial_requested','requested','bought','unfilled','budget','spent','unspent')}))
   a=stocks[y,family]
   stock_years.append(dict(run=n,year=y,family=family,old_stock=show(a['old_stock']),new_output=show(a['new_output']),total=show(a['quantity'])))
 if S['grid'][n]['TR']:
  d=H/'runs'/n
  for name,kind,result,idkey in [('choices.json','OWNER_CAPACITY','EXPANDED','project_id'),('owner_decisions.json','OWNER_MINE','FUNDED','candidate')]:
   for x in load(d,name):
    if x.get('settlement_enabled_payback') and x.get('result')==result:
     induced.append(dict(run=n,year=x['year'],project=x[idkey],kind=kind,settlement_unfilled=x['settlement_demand'],extra_sales=x['settlement_extra_sales'],earth_only_margin=x['earth_only_margin'],combined_margin=x['settlement_margin'],decision=x.get('decision_reference','')))
  for x in tr['investments']:
   if x['kind']=='MINE' and x.get('installed') and x.get('settlement_enabled_payback'):
    induced.append(dict(run=n,year=x['year'],project=x['project'],kind='SETTLEMENT_CAPACITY',settlement_unfilled=x['settlement_demand'],extra_sales=x['settlement_extra_sales'],earth_only_margin=x['earth_only_margin'],combined_margin=x['settlement_margin'],decision=x['decision']))
 for r in tr['sales']:
  k=r['seller'],r['buyer'],r['family']
  for f in ('quantity','value','freight','total'):flows[k][f]+=F(r[f])
 for i,(k,v) in enumerate(sorted(flows.items(),key=lambda kv:(-kv[1]['total'],kv[0]))[:20],1):routes.append(dict(run=n,rank=i,seller=k[0],buyer=k[1],family=k[2],**{f:show(v[f]) for f in ('quantity','value','freight','total')}))
 mex=defaultdict(Counter)
 for r in tr['sales']:
  if r['seller']=='MARS':
   for f in ('quantity','value','freight','total'):mex[r['buyer'],r['family']][f]+=F(r[f])
 for k,v in sorted(mex.items()):mars.append(dict(run=n,buyer=k[0],family=k[1],**{f:show(v[f]) for f in ('quantity','value','freight','total')}))
 for kind in ('HOUSING','MINE'):
  ir=[r for r in tr['investments'] if r['kind']==kind]
  investment_totals.append(dict(run=n,kind=kind,projects=len(ir),total_committed=show(sum((F(r['total_cost']) for r in ir),F())),external_committed=show(sum((F(c['amount']) for r in ir for c in r['contributors'] if c['investor']!=r['host']),F())),homes_commissioned=show(sum((F(r['homes']) for r in ir if r.get('installed')),F())),commissioned=sum(bool(r.get('installed')) for r in ir)))
 for r in tr['investments']:
  for c in r['contributors']:
   invest.append(dict(run=n,year=r['year'],commission_year=r['commission_year'],kind=r['kind'],host=r['host'],investor=c['investor'],amount=c['amount'],homes=r['homes'] if r['kind']=='HOUSING' else '0',total_cost=r['total_cost'],installed=bool(r.get('installed')),project=r['project']))
 del b,rows,mig,led,by,last,tr,flows,orders,stocks,ir,mex
 import gc;gc.collect()
p={n:sum(final[n].values(),F()) for n in names}
for n in names:
 attribution.append(dict(run=n,residents=round(p[n]),delta_vs_M0=round(p[n]-p['M0']),delta_vs_M7=round(p[n]-p['M7'])))
housing_hosts={r['host'] for r in invest if r['run']=='M7' and r['kind']=='HOUSING'}
mine_hosts={r['host'] for r in invest if r['run']=='M7' and r['kind']=='MINE'}
host_effect=[dict(body=b,residents_M7=round(final['M7'][b]),residents_M4=round(final['M4'][b]),difference=round(final['M7'][b]-final['M4'][b]),housing_investment=b in housing_hosts,mine_investment=b in mine_hosts) for b in sorted(housing_hosts|mine_hosts)]
def save(name,rows,fields=None):
 if rows:write(H/name,rows)
 else:(H/name).write_text(','.join(fields or ['run'])+'\n')
for name,rows in [('summary.csv',summary),('attribution.csv',attribution),('top15.csv',top),('mars_ceres_decades.csv',decades),('idle_money_decades.csv',idle),('binding_2226.csv',limits),('chart_ready.csv',chart),('investment_summary.csv',invest),('investment_totals.csv',investment_totals),('trade_routes_top20.csv',routes),('mars_exports.csv',mars),('investment_host_comparison.csv',host_effect),('settlement_orders_yearly.csv',order_years),('trade_stock_origin_yearly.csv',stock_years),('settlement_enabled_mines.csv',induced)]:save(name,rows)
lines=['# Bundle 10 — settlement trade and investment','', 'All 90 bodies, 20 sponsors, 2026–2226. M0 exactly matches L9; the six runs use audited ledgers. Leave-one-out effects are conditional on the remaining switches; this is not a full factorial design.','', '| Run | Residents | Occupied | Mercury share |','|---|---:|---:|---:|']
for x in summary:lines.append(f"|{x['run']}|{x['residents']:,}|{x['occupied']}|{x['mercury_share']:.2%}|")
lines+=['','M7 less M0: '+str(round(p['M7']-p['M0'])), 'Conditional LR: '+str(round(p['M7']-p['M6'])), 'Conditional trade: '+str(round(p['M7']-p['M5'])), 'Conditional investment: '+str(round(p['M7']-p['M4'])), 'Conditional compute: '+str(round(p['M7']-p['M8'])),'','|Rank|'+ '|'.join(names)+'|','|---:|'+ '|'.join(['---']*len(names))+'|']
for i in range(1,16):
 lines.append('|'+str(i)+'|'+'|'.join(next(f"{x['body']} {x['residents']:,}" for x in top if x['run']==n and x['rank']==i) for n in names)+'|')
lines+=['','## Settlement orders and output','Wanted is the funded quantity at delivered prices (initial target is also preserved); filled + funded unfilled = wanted. Cash not spent is the ceiling on the forecast, not a binding purchase contract. The forecast counts only the unfilled portion. FIFO stock history distinguishes current output from previous-year inventory.','Actual funded/commissioned mines whose same payback test failed without settlement orders: '+', '.join(n+': '+str(sum(x['run']==n for x in induced)) for n in names)+'. This is a marginal payback check, not proof a different candidate could not have been selected.','CSV: settlement_orders_yearly.csv, trade_stock_origin_yearly.csv, settlement_enabled_mines.csv.']
lines+=['','## Model choices','Trade buys remaining physical inventory after Earth clearing, at Earth posted price plus two Earth-leg freight quotes. Buyers consume the unit; there is no resale. Household baskets use equal budget shares across existing goods families; construction uses metals/silicates only, after local construction wages and existing material payments.','Settlement investments use a share of opening idle balance, after local housing and local capacity. Mine investments finance capacity increments, not new sponsor agents. Housing investment adds homes next year and earns 2% paid rent; no debt. Mine and housing investor returns are actual ledger transfers split 50/50.','Housing/mine effects by host are comparisons with the no-investment run (M4), not individually identified causal effects. The grid cannot separately identify the population effects of housing and mine financing.','Evidence: summary CSVs and exact per-run checks. All authored values PLACEHOLDER.']
(H/'REPORT.md').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:37]))
