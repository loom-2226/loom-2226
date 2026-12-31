"""PLACEHOLDER: settlement trade and cash-financed cross-body capital.
Only actual remaining public mine inventory may be sold; Earth clearing
continues unchanged. All cash movements use the existing kernel ledger."""
from pathlib import Path
from decimal import Decimal as D, ROUND_DOWN, ROUND_CEILING, localcontext
from fractions import Fraction as F
from collections import defaultdict
import json
H=Path(__file__).resolve().parent
SET=json.loads((H/'trade_settings.json').read_text())
ZERO=D(0)
ACTIVE_SPEC={}
def on(spec,key):return spec.get('trade_bundle',{}).get(key,False)
def val(spec,key):return D(spec.get('trade_bundle',{}).get(key,SET[key]))
def active(spec):return on(spec,'TR') or on(spec,'SI')
def state(c):
    if not hasattr(c,'trade_records'):
        c.trade_records=dict(sales=[],orders=[],investments=[],rent=[],returns=[],pending=[],equity={},housing_claims=[])
    return c.trade_records
def affordable_quantity(budget,price,stock,quantum):
    with localcontext() as ctx:
        ctx.prec=120
        return min(stock,(budget/price).quantize(quantum,rounding=ROUND_DOWN))
def route_freight(source,destination,year):
    # Existing public Earth-leg burden, via Earth as a routing proxy.
    import physical_place as pp
    import workfamily as wf
    if wf.active(ACTIVE_SPEC,"FG"):
        return wf.direct_freight(source,destination,year,pp)
    return pp.freight(source,year)+pp.freight(destination,year)
def distribute_return(e,k,c,year,p,amount,parents):
    from offworld_kernel.model import TxPurpose
    if not amount:return ZERO
    shares=state(c)['equity'].get(p.project,{})
    if not shares:return ZERO
    total=D(c.capital[p.project])
    paid=ZERO
    for b,principal in sorted(shares.items()):
        value=e.money(amount*D(principal)/total)
        if not value:continue
        paid+=return_split(e,k,c,year,p.cash,b,value,'MINE',p.project,parents)
    assert paid<=amount
    return paid
def return_split(e,k,c,year,source,investor,amount,kind,target,parents):
    from offworld_kernel.model import TxPurpose
    hh=e.money(amount*val(e.spec,'return_household_share'));inv=amount-hh
    ids=[]
    for a,dst in ((hh,e.accounts[investor]['household']),(inv,e.accounts[investor]['investment'])):
        if a:ids.append(k.transfer(year,source,dst,a,TxPurpose.OWNER_DISTRIBUTION,parent_ids=parents).id)
    state(c)['returns'].append(dict(year=year,investor=investor,kind=kind,target=target,amount=str(amount),household=str(hh),investment=str(inv),transactions=ids))
    return amount

def funded_unfilled(requested,sold,unspent,delivered_price,quantum):
    # Only remaining cash can support additional demand. A costlier actual
    # purchase may consume the whole budget before the initial unit target.
    return max(ZERO,min(requested-sold,affordable_quantity(unspent,delivered_price,max(ZERO,requested-sold),quantum)))
def stock_split(p,year,stock,quantity):
    # FIFO: Earth and settlement buyers both consume old stock first.
    output=ZERO
    for r in reversed(p.physical):
        if r['year']<year:break
        if r['year']==year and r['stage']=='EXTRACTED':output+=D(r['actual'])
    old=min(quantity,max(ZERO,stock-output));return old,quantity-old
def forecast_revenue(obs,body,year,freight=True,earth_only=False):
    """Earth seller pays freight; settlement buyer pays delivered freight,
    already removed from its funded unit order. No second freight debit."""
    import physical_place as pp
    earth=F(obs.get('earth_only_extra_sales',obs['expected_extra_sales']))
    extra=ZERO if earth_only else F(obs.get('settlement_extra_sales','0'))
    price=F(obs['market_price'])
    return earth*(price-(F(pp.freight(body,year)) if freight else F()))+F(extra)*price
def settlement_eligibility(obs,body,year,opex,maintenance,cost,payback_limit,freight=True):
    if not F(obs.get('settlement_extra_sales','0')):return {}
    earth_margin=forecast_revenue(obs,body,year,freight,True)-F(opex)-F(maintenance)
    combined=forecast_revenue(obs,body,year,freight)-F(opex)-F(maintenance)
    def passes(m):return m>0 and (payback_limit is None or F(cost)/m<=F(payback_limit))
    return {'earth_only_margin':str(earth_margin),'settlement_margin':str(combined),'settlement_enabled_payback':passes(combined) and not passes(earth_margin)}
def buy(e,k,c,year,body,source,budget,kind,parents=()):
    """Spend only an actual balance, by family; buy cheapest delivered
    currently stocked mine first. Sale records are separate from Earth sales."""
    if not on(e.spec,'TR') or budget<=0 or not c.market:return ZERO
    from offworld_kernel.model import TxPurpose,AccountKind
    from offworld_kernel.mvp_state import ActionKind
    import physical_place as pp
    L=state(c);opening=e.cash(k,source);budget=min(budget,opening);spent=ZERO
    order_id=f"{year}:{kind}:{body}" if kind in ("HOUSEHOLD","LIVING") else f"{year}:{kind}:{parents[0]}"
    if kind=='CONSTRUCTION':
        assert len(parents)==1
        receipts=getattr(c.market,'trade_receipts',None)
        if receipts is None:c.market.trade_receipts=receipts=set()
        assert parents[0] not in receipts,('reused construction receipt',parents[0])
        receipts.add(parents[0])
    ids=getattr(c.market,'trade_order_ids',None)
    if ids is None:c.market.trade_order_ids=ids=set()
    assert order_id not in ids,('duplicate funded order',order_id)
    ids.add(order_id)
    import workfamily as wf
    fams=wf.SET['living_import_families'] if kind=='LIVING' else SET['household_families' if kind=='HOUSEHOLD' else 'construction_families']
    if str(year) not in pp.QUOTES or body not in pp.QUOTES[str(year)]:return ZERO
    with localcontext() as ctx:
        ctx.prec=100
        for i,f in enumerate(fams):
            allocation=e.money(budget/D(len(fams))) if i<len(fams)-1 else budget-e.money(budget/D(len(fams)))*(len(fams)-1)
            remaining=allocation
            price=c.market.now[f]['price']
            offers=[]
            for p in c.project_states.values():
                if p.body==body or p.definition['material_family']!=f or p.body not in pp.QUOTES[str(year)] or p.node not in k.colonies:continue
                if p.project not in k.state.projects or k.state.projects[p.project].status!='OPERATING':continue
                stock=k.colonies[p.node].resource_inventory
                fr=route_freight(p.body,body,year)
                offers.append((price+fr,p.project,p,stock,fr))
            reference=min((x[0] for x in offers),default=price+pp.freight(body,year))
            requested=allocation/reference if reference else ZERO
            # Quantity forecast precision is authored; cash and stock identities are exact.
            requested=requested.quantize(val(e.spec,'quantity_quantum'),rounding=ROUND_DOWN)
            sold=ZERO
            for delivered,_,p,stock,fr in sorted(offers,key=lambda x:(x[0],x[1])):
                if not remaining:break
                actual=k.colonies[p.node].resource_inventory
                q=affordable_quantity(remaining,delivered,actual,val(e.spec,'quantity_quantum'))
                if not q:continue
                value=q*price;freight=q*fr;cost=value+freight
                assert cost<=remaining and q<=actual
                ev=k.event(year,p.sponsor,ActionKind.SELL,'SETTLEMENT_TRADE',(p.project,p.body,body,f,str(q),str(price),str(fr)),(p.project,*parents))
                tx=k.transfer(year,source,p.cash,value,TxPurpose.REVENUE,parent_ids=(ev.id,*parents))
                if pp.ACCOUNT not in k.state.accounts:k.add_account(pp.ACCOUNT,pp.ACCOUNT,k.state.accounts[c.market.buyer].node_id,AccountKind.SUPPLIER)
                ft=k.transfer(year,source,pp.ACCOUNT,freight,TxPurpose.TRANSPORT_PAYMENT,parent_ids=(ev.id,tx.id)) if freight else None
                k.colonies[p.node].resource_inventory-=q
                assert F(actual)-F(k.colonies[p.node].resource_inventory)==F(q)
                old_units,new_units=stock_split(p,year,actual,q)
                wages=e.pay_wage(k,year,p.body,p.cash,e.money(value*e.site_share),'site',(ev.id,tx.id))
                investor=distribute_return(e,k,c,year,p,(value-wages)*p.value('owner_return_share'),(ev.id,tx.id)) if on(e.spec,'SI') else ZERO
                p.physical.append(dict(year=year,stage='TRADED',quantity=str(q),revenue=str(value),tx=tx.id,inventory_before=str(actual),inventory_after=str(k.colonies[p.node].resource_inventory),evidence='PLACEHOLDER'))
                L['sales'].append(dict(year=year,buyer=body,seller=p.body,project=p.project,family=f,kind=kind,order_id=order_id,old_stock=str(old_units),new_output=str(new_units),quantity=str(q),price=str(price),freight_unit=str(fr),value=str(value),freight=str(freight),total=str(cost),wages=str(wages),investor_return=str(investor),stock_before=str(actual),stock_after=str(k.colonies[p.node].resource_inventory),decision=ev.id,transaction=tx.id,freight_transaction=ft.id if ft else None))
                remaining-=cost;spent+=cost;sold+=q
            unfilled=funded_unfilled(requested,sold,remaining,reference,val(e.spec,'quantity_quantum'))
            c.market.trade_demand[f]+=unfilled
            L['orders'].append(dict(year=year,buyer=body,kind=kind,family=f,order_id=order_id,source_account=source,source_receipt=parents[0] if parents else '',source_opening=str(opening),order_budget=str(budget),budget=str(allocation),initial_requested=str(requested),requested=str(sold+unfilled),bought=str(sold),unfilled=str(unfilled),reference_delivered_price=str(reference),spent=str(allocation-remaining),unspent=str(remaining)))
    return spent
def construction(e,k,c,year,b,source,amount,txid,already):
    if on(e.spec,'TR'):
        # Every construction budget is backed by one distinct paid capex
        # transaction, not the potentially shared vendor's whole balance.
        receipt=next(t for t in reversed(k.state.transactions[e.tx_start:]) if t.id==txid)
        assert receipt.year==year and receipt.destination_account==source and F(receipt.amount)==F(amount)
        assert 0<=already<=amount
        return buy(e,k,c,year,b,source,max(ZERO,amount-already),'CONSTRUCTION',(txid,))
    return ZERO
def pay_rent(e,k,c,year):
    if not on(e.spec,'SI'):return
    L=state(c)
    for claim in L['housing_claims']:
        if claim['commission_year']>year:continue
        b=claim['host'];source=e.accounts[b]['household']
        due=e.money(D(claim['amount'])*val(e.spec,'rent_rate'))
        paid=min(due,e.cash(k,source))
        if paid:return_split(e,k,c,year,source,claim['investor'],paid,'HOUSING',claim['project'],(claim['decision'],))
        L['rent'].append(dict(year=year,host=b,investor=claim['investor'],project=claim['project'],due=str(due),paid=str(paid),unpaid=str(due-paid)))
def install_housing(e,k,c,year):
    if not on(e.spec,'SI'):return
    from offworld_kernel.model import TxPurpose
    import demand
    L=state(c)
    for r in L['pending']:
        if r['kind'] not in ('HOUSING','SPIN_HOUSING') or r['commission_year']!=year or r.get('installed'):continue
        b=r['host'];amount=D(r['total_cost']);tx=k.transfer(year,r['escrow'],e.external[b],amount,TxPurpose.CAPEX,parent_ids=(r['decision'],))
        if r['kind']=='SPIN_HOUSING':e.spin_housing[b]+=D(r['homes'])
        else:e.housing[b]+=D(r['homes'])
        r.update(installed=True,install_transaction=tx.id)
        demand.local_purchase(e,k,c,year,b,amount,tx.id)
        for claim in r['contributors']:
            if claim['investor']!=b:L['housing_claims'].append(dict(claim,host=b,commission_year=year,project=r['project'],decision=r['decision']))

def install_mines(c,k,year):
    if not on(c.spec,'SI'):return
    from offworld_kernel.model import TxPurpose
    import growth
    L=state(c);e=c.local;projects={p.project:(key,p) for key,p in c.project_states.items()}
    for r in L['pending']:
        if r['kind']!='MINE' or r['commission_year']!=year or r.get('installed'):continue
        key,p=projects[r['project']];flow=c.lifecycles[key]
        amount=D(r['total_cost']);tx=k.transfer(year,r['escrow'],flow.supplier,amount,TxPurpose.CAPEX,parent_ids=(r['decision'],))
        asset=k.state.assets[p.asset];old=asset.capacity;asset.capacity+=c.step;asset.book_value+=amount
        p.family['quantity_per_operation']=str(growth.decimal(F(p.template['quantity_per_operation'])*F(asset.capacity)/F(p.template['productive_capacity'])))
        c.capital[p.project]+=amount;p.maintenance=c.capital[p.project]*c.expense
        equity=L['equity'].setdefault(p.project,{})
        for item in r['contributors']:
            b=item['investor'];equity[b]=str(D(equity.get(b,'0'))+D(item['amount']))
        r.update(installed=True,install_transaction=tx.id,old=str(old),new=str(asset.capacity))
        import moneyloop as ml
        ml.construction(e,k,year,p.body,flow.supplier,amount,tx.id)
        # Construction purchases use only the paid incremental capex balance.
        r["construction_vendor"]=flow.supplier
        r["construction_wages"]=str(e.money(amount*ml.val(e,"construction_wage_share")) if ml.on(e,"C") else ZERO)

def invest(e,k,c,year,body_rows):
    if not on(e.spec,'SI') or year==e.end:return
    from offworld_kernel.model import AccountKind,TxPurpose
    from offworld_kernel.mvp_state import ActionKind
    import habitat as hb
    import physical_place as pp
    import growth
    import local_demand as local
    L=state(c);q=D(1).scaleb(-e.demo['flow_decimal_places'])
    budgets={}
    for b in e.bodies:
        aid=e.accounts[b]['investment']
        # Leave domestic housing and required local capacity first. No
        # exporting balances when the body still has an unfunded own project.
        domestic=any(r['body']==b and r['year']==year and D(r['cost'])>D(r['paid']) for r in e.housing_rows[-len(e.bodies):]) or body_rows[b]['local_projects_blocked']>0
        budgets[b]=ZERO if domestic else min(e.cash(k,aid),e.money(e.investment_opening[b]*val(e.spec,'idle_investment_share')))
    def fund(host,kind,pid,cost,homes=ZERO,forecast=None):
        if cost<=0:return False
        aid=e.accounts[host]['investment']
        host_cash=e.cash(k,aid) if not body_rows[host]['local_projects_blocked'] and kind=='HOUSING' else (min(budgets[host],e.cash(k,aid)) if kind=='SPIN_HOUSING' else ZERO)
        if kind=='HOUSING' and host_cash>=cost:return False
        host_cash=min(host_cash,cost)
        need=cost-host_cash
        donors=sorted((b for b in budgets if b!=host and budgets[b]>0),key=lambda b:(-budgets[b],b))
        if sum((budgets[b] for b in donors),ZERO)<need:return False
        escrow=e.account(k,host,'foreign-capital',kind+':'+pid+':'+str(year),AccountKind.PROJECT_CASH)
        ev=k.event(year,'settlement:'+host,ActionKind.AUTHORIZE_ACTIVITY,'SETTLEMENT_INVESTMENT',(host,kind,pid,str(cost),str(homes)),())
        contributors=[]
        if host_cash:
            tx=k.transfer(year,aid,escrow,host_cash,TxPurpose.OTHER_INVESTMENT,parent_ids=(ev.id,))
            budgets[host]=min(budgets[host]-host_cash if kind=='SPIN_HOUSING' else budgets[host],e.cash(k,aid));contributors.append(dict(investor=host,amount=str(host_cash),transaction=tx.id))
        for b in donors:
            a=min(need,budgets[b]);need-=a;budgets[b]-=a
            if a:
                tx=k.transfer(year,e.accounts[b]['investment'],escrow,a,TxPurpose.OTHER_INVESTMENT,parent_ids=(ev.id,))
                contributors.append(dict(investor=b,amount=str(a),transaction=tx.id))
            if not need:break
        assert not need and F(e.cash(k,escrow))==F(cost)
        rec=dict(year=year,host=host,kind=kind,project=pid,total_cost=str(cost),homes=str(homes),contributors=contributors,escrow=escrow,decision=ev.id,commission_year=year+1)
        if forecast:rec.update(forecast)
        L['investments'].append(rec);L['pending'].append(rec)
        return True
    housing=[]
    for b in e.bodies:
        r=body_rows[b];P=D(r['residents']);K=e.housing[b]
        # Existing paid vacancies, not authored target population.
        inst=e.prepaid.get(b,ZERO) if hasattr(e,'prepaid') else ZERO
        J=D(r['site_jobs'])+D(r['inherited_service_jobs'])+D(r['local_jobs'])+inst
        desired=max(ZERO,J/e.workforce_fraction-P)
        gap=min(desired,max(ZERO,J/e.workforce_fraction-K)).quantize(q,rounding=ROUND_DOWN)
        if P<=0 or gap<=0:continue
        cost=(gap*hb.cost(e.spec,b,P)/hb.housing_base(e.spec,local.BUNDLE['housing_capacity_per_capital'])).quantize(e.quantum,rounding=ROUND_CEILING)
        if cost>0:housing.append((gap/cost,b,gap,cost))
    for _,b,gap,cost in sorted(housing,key=lambda x:(-x[0],x[1])):
        fund(b,'HOUSING','housing:'+b+':'+str(year),cost,gap)
    import workfamily as wf
    if wf.active(e.spec,'WF') and wf.active(e.spec,'SPIN'):
        ws=wf.spec_cfg(e.spec)
        for b in e.bodies:
            gp=e.groups[b]
            if wf.birth_factor(ws,b,year)>=wf.birth_factor(ws,b,year,True):continue
            # Build for workers seeking a family home; existing vacant stock meets demand first.
            gap=max(ZERO,gp.workers*D(ws['worker_to_family'])-max(ZERO,e.spin_housing[b]-gp.spin_families))
            unit=hb.cost(e.spec,b,body_rows[b]['residents'])/hb.housing_base(e.spec,local.BUNDLE['housing_capacity_per_capital'])*D(ws['spin_cost_multiple'])
            if gap and unit:
                funds=sum(budgets.values(),ZERO)
                homes=min(gap,funds/unit).quantize(q,rounding=ROUND_DOWN)
                cost=(homes*unit).quantize(e.quantum,rounding=ROUND_CEILING)
                if homes and cost:fund(b,'SPIN_HOUSING','spin:'+b+':'+str(year),cost,homes)
    # Finance the same physical increments as the existing owner selector.
    mines=[]
    for key,p in c.project_states.items():
        if p.asset not in k.state.assets or c.operating.get(p.project)!='ACTIVE':continue
        step=F(c.step)/F(p.template['productive_capacity']);required=growth.ratio(p)+step
        if c.book.balance[c.book.key(p)]<required:continue
        cost=growth.decimal(F(p.value('physical_construction_cost'))*step)
        qty=growth.decimal(F(p.template['quantity_per_operation'])*step)
        obs=c.market.observation(c.book.key(p)[1],qty)
        units=F(obs['expected_extra_sales']);opex=F(qty)*F(p.family_value('unit_opex'));maintenance=F(cost)*F(c.expense)
        margin=units*(F(obs['market_price'])-F(pp.freight(p.body,year)))-opex-maintenance
        if on(e.spec,'TR'):
            margin=forecast_revenue(obs,p.body,year)-opex-maintenance
            obs.update(settlement_eligibility(obs,p.body,year,opex,maintenance,cost,c.owner_payback))
        if margin<=0:continue
        pay=F(cost)/margin
        if c.owner_payback is not None and pay>F(c.owner_payback):continue
        mines.append((pay,p.project,p.body,cost,obs))
    for _,pid,b,cost,obs in sorted(mines,key=lambda x:(x[0],x[1])):fund(b,'MINE',pid,cost,forecast=obs if on(e.spec,'TR') else None)
