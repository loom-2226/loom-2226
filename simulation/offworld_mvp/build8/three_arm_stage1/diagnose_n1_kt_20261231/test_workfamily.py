from decimal import Decimal as D
from fractions import Fraction as F
from types import SimpleNamespace as NS
import workfamily as w
import habitat as hb, settlement_trade as tr
assert list(w.SET['grid'])==[f'P{i}' for i in range(11)]
assert not any(w.SET['switches'].values())
b=next(b for b in w.ENV if D(w.ENV[b]['gravity_g']['value'])<D('.35'))
year=w.SET['clock']['end']
assert w.birth_factor({**w.cfg('P0'),'GRAVITY':False},b,year)==1
assert w.birth_factor({**w.cfg('P0'),'QUALIFIED':True},b,year)>=w.birth_factor(w.cfg('P0'),b,year)
assert w.birth_factor(w.cfg('P0'),b,year,True)==1
p,detail=w.advance(w.cfg('P0'),b,year,w.Population(D(100),D(50),D(10)),D(300),D(100),D(200),D('.004'),D('.0004'),D('.001'),D('.003'),D(100),D('.25'),D(1),D('.02'),D('.008'),D(1),D('.004'),D('.02'),D('1e-18'))
assert F(p.total)==F(160)+F(detail['arrivals'])+F(detail['births'])-F(detail['deaths'])-F(detail['departures'])
assert detail['spin_births']>0
p2,d=w.advance({**w.cfg('P0'),'SPIN':False},b,year,w.Population(D(100),D(50)),D(300),D(0),D(200),D('.004'),D('.0004'),D('.001'),D('.003'),D(100),D('.25'),D(1),D('.02'),D('.008'),D(1),D('.004'),D('.02'),D('1e-18'))
assert p2.spin_families==0
assert w.annual_cost(w.cfg('P2'),b,year)==(D(0),D(0))
print('Workfamily grid, gravity, group identity, spin and recurring costs PASS')

# All catalog bodies are iterated, including bodies without physical quotes.
class MissingQuote:
    QUOTES={}
    def enabled(self,s,k):return s.get(k,False)
    def pull(self,b,y):raise AssertionError("unquoted migration called")
mp=MissingQuote()
assert w.migration_pull({"PULL":True},"unquoted",year,mp)==0
assert w.migration_pull({"PULL":False},"unquoted",year,mp)==1
print("Missing-quote migration path PASS")
