"""Read retained public ledgers; zero tolerance for money, payroll and goods."""
from audit_growth import load,H
from fractions import Fraction as F
import json,sys
from collections import defaultdict
name=sys.argv[1];d=H/'runs'/name
ident=load(d,'input_identity.json');spec=ident['settings']
cfg=json.loads((H/'local_demand_settings.json').read_text())
needs={x['need']:x for x in cfg['local_demand']['needs']}
body=load(d,'local_body_year.csv');rows={(r['year'],r['body']):r for r in body}
share=F(spec['supplier_wage_share']);local=defaultdict(F)
for r in load(d,'local_need_year.csv'):
 n=needs[r['need']];rate=F(n['unit_price'])*share/F(n['jobs_per_used_capacity'])
 jobs=F(r['local_jobs']);paid=F(r['payroll_paid'])
 assert jobs*rate==paid==F(r['spending'])*share
 local[r['year'],r['body']]+=paid
for key,r in rows.items():
 assert F(r['local_wages'])==local[key]+F(r['construction_payroll'])
 assert F(r['construction_jobs'])==F(r['construction_payroll'])*F(spec['moneyloop']['construction_jobs_per_currency'])
 assert F(r['money_residual'])==0
g=load(d,'growth_checks.json');assert g['body_money_nonzero']==g['nonzero_kernel_callbacks']==0
t=load(d,'trade_records.json') if any(spec.get('trade_bundle',{}).values()) else {'sales':[],'orders':[],'investments':[],'rent':[],'returns':[]}
tx=set();route=defaultdict(F);quantities=defaultdict(F);orders=defaultdict(list);receipts=set()
report=load(d,next(d.glob('*_report.json*')).name.removesuffix('.gz'))
physical={};fifo={}
for p in report['non_ceres_chain']:
 produced=defaultdict(F)
 for e in p['physical']:
    if e['stage']=='EXTRACTED':produced[e['year']]+=F(e['actual'])
    if e['stage']=='TRADED':
        q=F(e['quantity']);old=min(q,max(F(),F(e['inventory_before'])-produced[e['year']]))
        physical[e['tx']]=(p['project_id'],q,F(e['revenue']))
        fifo[e['tx']]=(old,q-old)
for r in t['sales']:
 q=F(r['quantity']);assert F(r['stock_before'])-q==F(r['stock_after'])>=0
 assert q*F(r['price'])==F(r['value']) and q*F(r['freight_unit'])==F(r['freight'])
 assert F(r['value'])+F(r['freight'])==F(r['total'])
 assert r['buyer']!=r['seller'] and r['decision'] and r['transaction'] not in tx
 assert physical[r['transaction']]==(r['project'],q,F(r['value']))
 assert (F(r['old_stock']),F(r['new_output']))==fifo[r['transaction']]
 tx.add(r['transaction']);route[r['order_id'],r['family']]+=F(r['total']);quantities[r['order_id'],r['family']]+=q
assert set(physical)==tx
for r in t['orders']:
 assert F(r['budget'])==F(r['spent'])+F(r['unspent']) and F(r['unspent'])>=0
 assert F(r['requested'])==F(r['bought'])+F(r['unfilled'])
 assert 0<=F(r['unfilled'])*F(r['reference_delivered_price'])<=F(r['unspent'])
 assert F(r['unfilled'])<=max(F(),F(r['initial_requested'])-F(r['bought']))
 route[r['order_id'],r['family']]-=F(r['spent'])
 quantities[r['order_id'],r['family']]-=F(r['bought'])
 orders[r['order_id']].append(r)
assert all(x==0 for x in route.values()) and all(x==0 for x in quantities.values())
for key,rs in orders.items():
 assert len({r['family'] for r in rs})==len(rs)
 first=rs[0]
 assert all(r['source_account']==first['source_account'] and r['order_budget']==first['order_budget'] for r in rs)
 assert sum(F(r['budget']) for r in rs)==F(first['order_budget'])<=F(first['source_opening'])
 receipt=first['source_receipt']
 if receipt:
    assert receipt not in receipts
    receipts.add(receipt)
for r in t['investments']:
 assert sum(F(z['amount']) for z in r['contributors'])==F(r['total_cost']) and r['decision']
 assert all(z['transaction'] for z in r['contributors'])
 if r.get('installed'):assert r['install_transaction']
for r in t['rent']:assert F(r['due'])==F(r['paid'])+F(r['unpaid']) and F(r['unpaid'])>=0
for r in t['returns']:assert F(r['amount'])==F(r['household'])+F(r['investment']) and r['transactions']
result={'local_payroll_exact':True,'money_exact':True,'inventory_exact':True,'funded_orders_exact':True,'trade_transactions':len(tx),'investments':len(t['investments'])}
(d/'trade_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(name,result)
