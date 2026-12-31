from decimal import Decimal as D,ROUND_DOWN
from collections import defaultdict
from types import SimpleNamespace
import moneyloop as m
class Economy:
    quantum=D('0.000000000001');spend_share=D('.8');supplier_share=D('.5')
    def __init__(self,s):self.spec={'moneyloop':s};self.accounts={'x':{'household':'h'}};self.loop_construction=defaultdict(D)
    def money(self,v):return D(v).quantize(self.quantum,rounding=ROUND_DOWN)
    def cash(self,k,a):return k.b[a]
    def pay_wage(self,k,y,b,s,a,kind,p):k.transfer(y,s,'h',a,None,parent_ids=p);return a
class Kernel:
    def __init__(self):self.b={'h':D(0),'supplier':D(150),'vendor':D(100)}
    def transfer(self,y,s,d,a,p,**kw):assert self.b[s]>=a;self.b[s]-=a;self.b[d]+=a
    def event(self,*a):return SimpleNamespace(id='event')
k=Kernel();e=Economy({'A':True,'B':True,'C':True,'profit_return':'0.9'})
assert m.share(e,D(0))==D('.8') and m.share(e,D(1000))==D('.9')
assert m.sale(e,D('0.000000000003'))==D('0.000000000002')
assert m.return_profit(e,k,2026,'x','supplier',D(50),D(100),('sale',))==(D(45),D(5))
assert k.b['supplier']==100 and k.b['h']==50
m.construction(e,k,2026,'x','vendor',D(100),'capex');assert e.loop_construction['x']==25 and k.b['vendor']==75 and k.b['h']==75
assert sum(k.b.values())==250
assert e.loop_construction['x']*m.val(e,'construction_jobs_per_currency')==37500
assert m.share(Economy({}),D(1000))==D('.8')
assert m.sale(Economy({}),D('0.000000000003'))==D('0.000000000003')
print('moneyloop unit checks PASS')
