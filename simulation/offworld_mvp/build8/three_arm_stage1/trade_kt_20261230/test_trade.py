from decimal import Decimal as D
from fractions import Fraction as F
from types import SimpleNamespace as NS
import settlement_trade as tr
import capital, physical_place as pp
assert tr.affordable_quantity(D(1),D(3),D(1),D('.001'))==D('.333')
assert tr.affordable_quantity(D(10),D(3),D(1),D('.001'))==D(1)
for s in tr.SET['grid'].values(): assert bool(s['TR'])==s['TR']
assert not tr.active({})
# Three differently dated quote rows: learning may change price only.
capital.BASE_QUOTES={'2026':{'b':{'price_usd':'100','exhaust_velocity':'10','arrival_delta_v':'3','departure_delta_v':'2'}},'2027':{'b':{'price_usd':'80','exhaust_velocity':'11','arrival_delta_v':'3','departure_delta_v':'2'}}}
capital.begin(NS(spec={'capital_bundle':{'LR':True}},first=2026),NS(),2027)
assert pp.QUOTES['2027']['b']['exhaust_velocity']=='11'
assert D(pp.QUOTES['2027']['b']['price_usd'])==80
class K:
 def __init__(self): self.balance={'cash':D(10),'hh':D(0),'inv':D(0)}
 def transfer(self,y,s,d,a,p,**kw):
  assert self.balance[s]>=a;self.balance[s]-=a;self.balance[d]+=a
  return NS(id=s+':'+d)
class E:
 spec={'trade_bundle':{'SI':True}}
 accounts={'b':{'household':'hh','investment':'inv'}}
 def money(self,a):return a.quantize(D('.000001'))
k=K();c=NS()
assert tr.return_split(E(),k,c,2027,'cash','b',D(4),'MINE','p',())==4
assert k.balance=={'cash':D(6),'hh':D(2),'inv':D(2)}
assert sum(k.balance.values())==10
print('Bundle 10 unit checks PASS')
# Two mines sell only the actual inventory, cheapest delivered first; retrying
# an exhausted stock cannot sell a second time. No fake Earth buyer account.
class TradeKernel:
 def __init__(self):
  self.state=NS(accounts={a:NS(balance=v,node_id='earth') for a,v in {'buyer':D(100),'cheap_cash':D(0),'dear_cash':D(0),'wages':D(0),'house':D(0),'earth':D(0)}.items()},projects={p:NS(status='OPERATING') for p in ('cheap','dear')})
  self.colonies={x:NS(resource_inventory=D(1)) for x in ('c','d')}
  self.seq=0
 def transfer(self,y,s,d,a,p,**kw):
  assert self.state.accounts[s].balance>=a
  self.state.accounts[s].balance-=a;self.state.accounts[d].balance+=a;self.seq+=1
  return NS(id=str(self.seq))
 def add_account(self,a,o,n,kind):self.state.accounts[a]=NS(balance=D(0),node_id=n)
 def event(self,*a):self.seq+=1;return NS(id=str(self.seq))
class TradeEconomy:
 spec={'trade_bundle':{'TR':True,'SI':False}}
 site_share=D('.15')
 def cash(self,k,a):return k.state.accounts[a].balance
 def money(self,a):return a.quantize(D('.000000000001'))
 def pay_wage(self,k,y,b,s,a,kind,parents):k.transfer(y,s,'wages',a,None);return a
def mine(pid,b,node):return NS(project=pid,body=b,node=node,cash=pid+'_cash',definition={'material_family':'METALS'},sponsor='s',physical=[])
from collections import defaultdict
k=TradeKernel();e=TradeEconomy();c=NS(market=NS(now={f:{'price':D(1)} for f in tr.SET['household_families']},buyer='earth',trade_demand=defaultdict(D)),project_states={'cheap':mine('cheap','near','c'),'dear':mine('dear','far','d')})
pp.QUOTES={'2027':{b:{'departure_delta_v':d,'arrival_delta_v':'0','exhaust_velocity':'10'} for b,d in [('near','1'),('far','5'),('dest','1')]}}
spent=tr.buy(e,k,c,2027,'dest','buyer',D(100),'HOUSEHOLD')
assert [r['seller'] for r in tr.state(c)['sales']]==['near','far']
assert all(x.resource_inventory==0 for x in k.colonies.values())
try:tr.buy(e,k,c,2027,'dest','buyer',D(10),'HOUSEHOLD')
except AssertionError:pass
else:raise AssertionError('duplicate household order accepted')
assert tr.buy(e,k,c,2027,'dest','buyer',D(10),'CONSTRUCTION',('paid-capex',))==0
assert sum(x.balance for x in k.state.accounts.values())==100
assert sum(F(r['total']) for r in tr.state(c)['sales'])==F(spent)
print('Trade inventory, ordering and exact money checks PASS')

# Gross 10, filled 6, expensive freight exhausts the available budget -> no
# phantom quantity. Remaining 3 cash at delivered price 2 buys 1.5 units.
assert tr.funded_unfilled(D(10),D(6),D(0),D(2),D('.001'))==0
assert tr.funded_unfilled(D(10),D(6),D(3),D(2),D('.001'))==D('1.5')
assert tr.funded_unfilled(D(10),D(10),D(20),D(2),D('.001'))==0
for r in tr.state(c)['orders']:
 assert F(r['requested'])==F(r['bought'])+F(r['unfilled'])
 assert F(r['unfilled'])*F(r['reference_delivered_price'])<=F(r['unspent'])
assert sum(F(r['unfilled']) for r in tr.state(c)['orders'] if r['family']=='METALS')==F(c.market.trade_demand['METALS'])
from simple_market import Market
m=Market.__new__(Market);m.spec={};m.previous={'METALS':{'demand':D(100),'offered':D(99)}};m.trade_previous={'METALS':D(30)}
assert m.forecast('METALS',D(10))==F(10,109)
m.spec={'trade_bundle':{'TR':True}}
assert m.forecast('METALS',D(10))==F(310,109)
m.previous['METALS']['offered']=D(110)
assert m.forecast('METALS',D(10))==F(300,120)
assert tr.stock_split(NS(physical=[{'year':2027,'stage':'EXTRACTED','actual':'4'}]),2027,D(7),D(5))==(D(3),D(2))
assert tr.stock_split(NS(physical=[{'year':2026,'stage':'EXTRACTED','actual':'4'}]),2027,D(7),D(5))==(D(5),D(0))
print('Funded unmet demand, unique orders, FIFO and OFF forecast checks PASS')
