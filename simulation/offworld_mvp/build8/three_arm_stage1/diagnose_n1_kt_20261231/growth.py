"""Annual mine operations and competing, receipt-funded additions to existing assets."""
from collections import defaultdict, Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import physical_place as pp
import settlement_trade as trade
from copy import deepcopy
import owner_reinvestment as ow
import expansion as ex
import fast_runtime as fast
from simple_market import Market
from offworld_kernel.model import TxPurpose
from offworld_kernel.mvp_state import ActionKind

CONFIG=None

def decimal(q):
    q=F(q)
    z=D(q.numerator)/D(q.denominator)
    assert F(z)==q
    return z

def ratio(p):
    return F(p.family_value("quantity_per_operation"))/F(p.template["quantity_per_operation"])

def fee(p):
    return getattr(p,"maintenance",D(0))

class GrowthCampaign(ow.OwnerCampaign):
    def __init__(self,*args,**kw):
        super().__init__(*args,**kw)
        self.original=deepcopy(self.book.table)
        self.tranches=set()
        self.changes=[]
        self.additions=[]
        self.choices=[]
        self.operating={}
        self.annual=[]
        self.maintenance=[]
        self.price_rows=[]
        self.expense=D(self.spec["maintenance_rate"])
        self.step=D(CONFIG["capacity_step"])
        self.capital={}
        self.outcomes=Counter()
        self.market=Market(self) if self.spec.get("shared_demand",False) else None

    def _definition(self,*args):
        d=super()._definition(*args)
        if self.spec.get("shared_demand",False):
            # Shared buyer funds sales; retain the empty legacy account only
            # for existing start protocol and account provenance.
            d["buyer"]["endowment"]="0"
        return d

    def on_year(self,year,k,rows):
        self.outcomes.clear()
        if self.market:
            with localcontext() as ctx:
                ctx.prec=self.local.demo["decimal_working_precision"]
                self.market.begin(year,self.original,{f:D(CONFIG["index_paths"][self.spec["price_index"]][f][str(year)]) for f in self.original})
        for c in self.pending_candidates.values():
            p=c["state"]
            p.family=self.book.table[self.book.key(p)[1]]
        # Annual price is always based on the original quoted price, never compounded.
        for f,t in self.book.table.items():
            idx=CONFIG["index_paths"][self.spec["price_index"]][f][str(year)]
            t["unit_sale_price"]=str(self.market.now[f]["price"] if self.market else D(self.original[f]["unit_sale_price"])*D(idx))
            self.price_rows.append(dict(year=year,family=f,index=idx,unit_sale_price=t["unit_sale_price"]))
        for p in self.project_states.values():
            p.family["unit_sale_price"]=self.book.table[self.book.key(p)[1]]["unit_sale_price"]
        # Larger finite-decimal operands must not lose money when adding maintenance and growth charges.
        with localcontext() as context:
            context.prec=self.local.demo["decimal_working_precision"]
            super().on_year(year,k,rows)
            if self.market:self.market.close(year,self.project_states,k)
        self.annual.append(dict(year=year,**self.outcomes))

    def review_completed(self,k,year):
        super().review_completed(k,year)
        # Apply the first crossing once per observed body/family, even if all sites are idle.
        for (b,f),balance in list(self.book.balance.items()):
            for i,t in enumerate(self.spec["tranches"]):
                mark=(b,f,i)
                idx=CONFIG["index_paths"][self.spec["price_index"]][f][str(year)]
                if mark in self.tranches or D(idx)<D(t["level"]):continue
                self.tranches.add(mark)
                q=F(t["units"])
                self.book.balance[b,f]+=q
                self.book.discovered[b,f]+=q  # combined additions for kernel resource mirrors only
                self.book.events.append(dict(year=year,body=b,family=f,action="PRICE_TRANCHE",units=str(q),
                    level=t["level"],index=idx,remaining_units=str(self.book.balance[b,f])))
                for p in self.project_states.values():
                    if self.book.key(p)==(b,f):
                        self.book.sync(p,k)
                        break

    def _start_proposal(self,k,candidate,year):
        ok=super()._start_proposal(k,candidate,year)
        if ok:
            p=candidate["state"]
            self.capital[p.project]=D(candidate["commitment"])
            p.template=self.original[self.book.key(p)[1]]
            p.family=deepcopy(p.family)
            p.maintenance=self.expense*self.capital[p.project]
        return ok

    def _policy_filter(self,k,candidates,year):
        # Ordinary new starts keep the inherited selector. An asset addition is not a start.
        if self.spec["C"]:
            by_group=defaultdict(list)
            for key,p in self.project_states.items():
                if p.asset in k.state.assets and (self.spec["A"] or year in fast._operation_years(p,self.sale_cap)):
                    by_group[ow.group(p)].append((p,self.lifecycles[key]))
            for c in list(candidates):
                if ex.kind(c)!="FURTHER":continue
                parent=self.project_states[c["body"],c["sponsor"]]
                g=ow.group(parent)
                sources=self.owner_sources[g]
                available=ow.total(z[2] for z in sources)*self.owner_share
                usable=ow.total(z[3] for z in sources)
                options=[]
                def test(p,kind,cost,quantity,required,flow=None):
                    f=self.book.key(p)[1]
                    obs=self.market.observation(f,quantity) if self.spec.get("owner_market",False) else {}
                    margin=(F(obs["expected_extra_sales"])*F(obs["market_price"])-F(quantity)*F(p.family_value("unit_opex")) if obs else F(quantity)*(F(p.family_value("unit_sale_price"))-F(p.family_value("unit_opex"))))-F(cost)*F(self.expense)
                    if pp.enabled(self.spec,"FREIGHT"):margin-=F(obs["expected_extra_sales"] if obs else quantity)*F(pp.freight(p.body,year))
                    if obs and trade.on(self.spec,"TR"):
                        freight=pp.enabled(self.spec,"FREIGHT")
                        margin=trade.forecast_revenue(obs,p.body,year,freight)-F(quantity)*F(p.family_value("unit_opex"))-F(cost)*F(self.expense)
                        obs.update(trade.settlement_eligibility(obs,p.body,year,F(quantity)*F(p.family_value("unit_opex")),F(cost)*F(self.expense),cost,self.owner_payback,freight))
                    pay=F(cost)/margin if margin>0 else None
                    reason=None
                    if self.book.balance[self.book.key(p)]<required:reason="no_deposit"
                    elif pay is None or (self.owner_payback is not None and pay>F(self.owner_payback)):reason="payback_test"
                    elif cost>usable:reason="not_affordable"
                    elif cost>available:reason="share_limit"
                    row=dict(year=year,owner=g[0],body=g[1],project_id=p.project,kind=kind,
                             cost=str(cost),margin=str(margin),required_units=str(required),payback=str(pay),
                             available=str(available),usable=str(usable),result=reason or "lower_rank")
                    row.update(obs)
                    self.choices.append(row)
                    if not reason:options.append((pay,row,p,flow))
                new=c["state"]
                test(new,"FURTHER",D(c["commitment"]),new.family_value("quantity_per_operation"),F(1))
                for p,flow in by_group[g]:
                    step=F(self.step)/F(p.template["productive_capacity"])
                    cost=decimal(F(p.value("physical_construction_cost"))*step)
                    qty=decimal(F(p.template["quantity_per_operation"])*step)
                    test(p,"CAPACITY",cost,qty,ratio(p)+step,flow)
                if not options:
                    if self.spec.get("owner_market",False):
                        # The inherited return route must not bypass the market
                        # payback test for a new further project.
                        new_row=self.choices[-(len(by_group[g])+1)]
                        if new_row["result"]=="payback_test":
                            candidates.remove(c)
                            self.union_reasons["payback_test"]+=1
                    continue
                pay,row,p,flow=min(options,key=lambda x:x[0])
                if flow is None:
                    row["result"]="REFERRED_TO_SELECTOR"
                    continue
                self.expand(k,year,g,p,flow,row,sources)
                candidates.remove(c)
                self.pending_candidates.pop(ex.ckey(c),None)
        return super()._policy_filter(k,candidates,year)

    def expand(self,k,year,g,p,flow,row,sources):
        cost=D(row["cost"])
        event=k.event(year,p.sponsor,ActionKind.AUTHORIZE_ACTIVITY,"CAPACITY_ADDITION",
                      (p.project,p.asset,str(self.step),str(cost)),(p.plan,p.project))
        needed=cost
        debits=[]
        for pid,aid,balance,usable in sources:
            if not needed:break
            use=needed if needed<=usable else usable
            if not use:continue
            assert k.state.accounts[aid].balance==balance
            refs=[];left=use
            for lot in self.owner_lots[aid]:
                q=left if left<=lot["remaining"] else lot["remaining"]
                refs.append(dict(receipt=lot["receipt"],amount=str(q)))
                left-=q
                if not left:break
            assert left==0
            tx=k.transfer(year,aid,flow.supplier,use,TxPurpose.CAPEX,parent_ids=(event.id,*[x["receipt"] for x in refs]))
            debits.append(dict(source=pid,amount=str(use),transaction=tx.id,receipts=refs))
            needed-=use
        assert needed==0
        asset=k.state.assets[p.asset]
        old=asset.capacity
        asset.capacity+=self.step
        asset.book_value+=cost
        p.family["quantity_per_operation"]=str(decimal(F(p.template["quantity_per_operation"])*F(asset.capacity)/F(p.template["productive_capacity"])))
        self.capital[p.project]+=cost
        p.maintenance=self.capital[p.project]*self.expense
        row.update(result="EXPANDED",decision_reference=event.id)
        self.additions.append(dict(year=year,owner=g[0],body=g[1],project_id=p.project,asset=p.asset,
            old=str(old),new=str(asset.capacity),cost=str(cost),decision_reference=event.id,debits=debits))
        self.outcomes["expansions"]+=1

    def cycle(self,k,p,flow,year,commission):
        # Physical and profitability tests set eligibility. Cash blocks are separately visible.
        if p.asset not in k.state.assets:return
        q=p.family_value("quantity_per_operation")
        price=p.family_value("unit_sale_price")
        offer=(self.market.sale_quantity(k,self.book.key(p)[1],q+(k.colonies[p.node].resource_inventory if p.node in k.colonies else D(0))) if self.market else min(p.family_value("demand_per_year"),q))
        revenue=offer*price
        if pp.enabled(self.spec,"FREIGHT"):revenue-=offer*pp.freight(p.body,year)
        cost=q*p.family_value("unit_opex")
        margin=revenue-self.local.money(revenue*self.local.site_share)-cost-fee(p)
        pool=self.book.balance[self.book.key(p)]
        reason=None
        if self.spec["A"]:
            if pool<ratio(p):reason="DEPOSIT"
            elif margin<=0:reason="MARGIN"
        elif not commission:
            if year not in fast._operation_years(p,self.sale_cap):reason="SCHEDULE"
            elif pool<=0:reason="DEPOSIT"
        state="IDLE" if reason else "ACTIVE"
        if self.operating.get(p.project)!=state:
            self.changes.append(dict(year=year,body=p.body,project_id=p.project,previous=self.operating.get(p.project),
                state=state,reason=reason or "ELIGIBLE",margin=str(margin),known=str(pool),required=str(ratio(p)),
                reference=p.project+"@"+str(year)))
            self.operating[p.project]=state
        self.outcomes[state]+=1
        if reason:self.outcomes[reason]+=1
        self.outcomes["capacity"]+=k.state.assets[p.asset].capacity
        if commission or reason:return
        second=year==p.offset_year("operation_year_2")
        cash=k.state.accounts[p.cash].balance
        reinvest=k.state.accounts[p.reinvestment].balance
        if (reinvest if second else cash)<cost:
            self.cash_blocks.append(dict(body=p.body,project_id=p.project,year=year,cash=str(cash),required=str(cost),
                                         reinvestment=str(reinvest),profitable=margin>0))
            return
        extraction=flow._operate(k,year,p.observation_id,False)
        if self.market:
            self.market.now[self.book.key(p)[1]]["produced"]+=extraction.actual_extracted
            if self.market.sell(flow,k,year) is None:return
        else:flow._sell(k,year,p.observation_id)
        if fee(p):
            tx=k.transfer(year,p.cash,flow.supplier,fee(p),TxPurpose.OPEX,parent_ids=(p.project,p.sales[year].transaction_id))
            self.maintenance.append(dict(year=year,project_id=p.project,capital=str(self.capital[p.project]),
                                         amount=str(fee(p)),transaction=tx.id))
        flow._distribute(k,year)
