# PLACEHOLDER: local cash circulation; no new money or imputed employment.
from decimal import Decimal as D, ROUND_DOWN, localcontext
from fractions import Fraction as F
from pathlib import Path
import json
from offworld_kernel.model import TxPurpose
from offworld_kernel.mvp_state import ActionKind
SET=json.loads(Path(__file__).with_name('moneyloop_settings.json').read_text())
def on(e,key):return e.spec.get('moneyloop',{}).get(key,False)
def active(e):return any(on(e,k) for k in ('A','B','C'))
def val(e,key):return D(e.spec.get('moneyloop',{}).get(key,SET[key]))
def share(e,p):
    if not on(e,'B'):return e.spend_share
    return 1-(1-e.spend_share)/(1+p/val(e,'retention_population_reference'))
def sale(e,paid):
    # Currency denominations must support exact 50% payroll, not fractional money.
    if not active(e):return paid
    assert e.supplier_share==D('0.5')
    unit=e.quantum*2
    return (paid//unit)*unit
def construction(e,k,year,b,source,amount,txid):
    if not on(e,'C'):return
    payroll=e.money(D(amount)*val(e,'construction_wage_share'))
    if not payroll:return
    assert e.cash(k,source)>=payroll
    got=e.pay_wage(k,year,b,source,payroll,'local',(txid,))
    assert F(got)==F(payroll)
    e.loop_construction[b]+=got
def return_profit(e,k,year,b,source,profit,old,parents):
    if not on(e,'A'):return D(0),D(0)
    current=e.money(profit*val(e,'profit_return'))
    release=e.money(old*val(e,'idle_release'))
    assert current+release<=e.cash(k,source)
    if current:k.transfer(year,source,e.accounts[b]['household'],current,TxPurpose.OWNER_DISTRIBUTION,parent_ids=parents)
    if release:
        ev=k.event(year,'settlement:'+b,ActionKind.AUTHORIZE_ACTIVITY,'SUPPLIER_IDLE_RELEASE',(source,str(old),str(release)),())
        k.transfer(year,source,e.accounts[b]['household'],release,TxPurpose.OWNER_DISTRIBUTION,parent_ids=(ev.id,))
    return current,release
