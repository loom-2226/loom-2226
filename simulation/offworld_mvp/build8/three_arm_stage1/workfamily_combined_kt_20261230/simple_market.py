"""One authored demand pool per family. No hidden-world fields."""
from decimal import Decimal as D, localcontext, ROUND_DOWN
from fractions import Fraction as F
from collections import defaultdict
from offworld_kernel.model import AccountKind,TxPurpose
import physical_place as pp
import settlement_trade as trade
from lifecycle import (CommodityMarketEnvelope, build_sale_decision_request, SaleDecision,
                       SaleDecisionOutcome, SaleReasonCode)

class Market:
    def __init__(self, campaign):
        self.params=campaign.spec["market_families"];self.spec=campaign.spec
        self.first=campaign.local.first
        self.precision=campaign.local.demo["flow_decimal_places"]
        self.rounding=campaign.local.demo["rounding"]
        self.buyer=campaign.scenario["project"]["buyer"]["account"]
        self.base={f:D(t["unit_sale_price"]) for f,t in campaign.original.items()}
        self.rows=[];self.offers=[];self.previous={};self.now={}
        self.shared_account=campaign.spec.get("shared_earth_account",False)
        self.cash_audit=[];self.shortfalls=defaultdict(F)
        self.reference=self.base.copy()
        self.trade_previous=defaultdict(D);self.trade_demand=defaultdict(D)
        self.begin(self.first,campaign.original,{f:D(1) for f in self.params})
        self.close(self.first,{},None)

    def begin(self,year,original,indices):
        self.now={}
        self.trade_demand=defaultdict(D)
        self.trade_order_ids=set()
        self.shortfalls.clear()
        for f,p in self.params.items():
            prev=self.previous.get(f)
            with localcontext() as ctx:
                ctx.prec=self.precision;ctx.rounding=self.rounding
                from growth3 import earth_growth
                factor=earth_growth(self.spec,year,self.first)
                demand=D(p["starting_quantity"])*(factor if factor is not None else (1+D(p["growth"]))**(year-self.first))
                if prev and prev["offered"] and D(p["k"]):
                    self.base[f]*=(prev["demand"]/prev["offered"])**D(p["k"])
            price=self.base[f]*indices[f]
            if D(p.get("e","0")):
                with localcontext() as ctx:
                    ctx.prec=self.precision;ctx.rounding=self.rounding
                    demand*=(self.reference[f]/price)**D(p["e"])
            assert demand>0 and price>0
            self.now[f]=dict(year=year,family=f,demand=demand,offered=D(0),produced=D(0),
                             sold=D(0),remaining=demand,price=price,base_price=self.base[f],
                             unsold_stock=D(0),revenue=D(0),realized_price=None)

    def forecast(self,f,q):
        # A prospective seller receives a capacity-weighted share of last year's
        # unmet physical demand, bounded by its own production.
        prev=self.previous[f]
        unmet=max(F(),F(prev["demand"])-F(prev["offered"]))
        if trade.on(self.spec,"TR"):unmet+=F(self.trade_previous.get(f,0))
        q=F(q)
        if unmet<=0:return F(0)
        return min(q,unmet*q/(F(prev["offered"])+q))

    def sale_quantity(self,k,f,inventory):
        row=self.now[f]
        quantity=min(inventory,row["remaining"])
        if quantity*row["price"]>k.state.accounts[self.buyer].balance:
            with localcontext() as ctx:
                ctx.rounding=ROUND_DOWN
                # One discrete model resource quantity representation, using
                # the existing authored decimal places. This is the affordable
                # quantity paid for, not a tolerance on the demand identity.
                quantity=(k.state.accounts[self.buyer].balance/row["price"]).quantize(D(1).scaleb(-self.precision),rounding=ROUND_DOWN)
        return quantity

    def sell(self,flow,k,year):
        p=flow.p;f=p.definition["material_family"];row=self.now[f]
        inventory=k.colonies[p.node].resource_inventory
        row["offered"]+=inventory
        q=self.sale_quantity(k,f,inventory)
        requested=min(inventory,row["remaining"])
        if q<requested:
            assert F(requested)*F(row["price"])>F(k.state.accounts[self.buyer].balance)
            self.shortfalls[f]+=F(requested)-F(q)
        entry=dict(year=year,family=f,project_id=p.project,offered=str(inventory),sold=str(q),
                   remaining_before=str(row["remaining"]),price=str(row["price"]),decision_reference=p.ids["sale_decision_prefix"]+str(year))
        if not q:
            entry["result"]="NO_DEMAND_OR_BUYER_CASH"
            self.offers.append(entry)
            return None
        envelope=CommodityMarketEnvelope(p.ids["market_prefix"]+str(year),year,p.resource,
            self.buyer,row["price"],row["remaining"],p.definition["currency"],p.definition["resource_unit"],
            p.ids["market_source"],"SYNTHETIC_NOT_REAL_DEMAND")
        k.register_market_envelope(envelope)
        request=build_sale_decision_request(p.ids["sale_request_prefix"]+str(year),year,p.project,p.resource,envelope.id,p.observation_id)
        decision=SaleDecision(p.ids["sale_decision_prefix"]+str(year),request.id,flow.sponsor,SaleDecisionOutcome.OFFER,
            q,p.ids["sale_decision_reason"],SaleReasonCode.MARKET_OFFER_AUTHORIZED,(),p.ids["sale_decision_evidence_prefix"]+str(year),p.policy).validate_protocol(request)
        before=k.state.accounts[self.buyer].balance
        rec=k.clear_market_sale(year,flow.sponsor,request,decision)
        assert rec.cleared_quantity==q
        if pp.enabled(self.spec,"FREIGHT"):
            unit=pp.freight(p.body,year);amount=q*unit
            assert 0<=amount<=rec.transaction_value
            if pp.ACCOUNT not in k.state.accounts:
                k.add_account(pp.ACCOUNT,pp.ACCOUNT,k.state.accounts[self.buyer].node_id,AccountKind.SUPPLIER)
            opening=k.state.accounts[pp.ACCOUNT].balance
            tx=k.transfer(year,p.cash,pp.ACCOUNT,amount,TxPurpose.TRANSPORT_PAYMENT,parent_ids=(p.project,rec.transaction_id)) if amount else None
            closing=k.state.accounts[pp.ACCOUNT].balance
            assert F(closing)-F(opening)==F(amount)
            p.freight_paid_current=amount
            entry.update(body=p.body,freight_unit=str(unit),freight_paid=str(amount),freight_transaction=tx.id if tx else None,freight_account=pp.ACCOUNT,freight_opening=str(opening),freight_closing=str(closing),seller_net=str(rec.transaction_value-amount))
        row["sold"]+=q;row["remaining"]-=q;row["revenue"]+=rec.transaction_value
        assert F(row["demand"])==F(row["sold"])+F(row["remaining"])
        p.buyer_checks.append(dict(year=year,before=str(before),paid=str(rec.transaction_value),after=str(k.state.accounts[self.buyer].balance)))
        p.physical.append(dict(year=year,stage="SOLD",quantity=str(q),revenue=str(rec.transaction_value),
            tx=rec.transaction_id,buyer_after=str(k.state.accounts[self.buyer].balance),
            project_cash=str(k.state.accounts[p.cash].balance),evidence="PLACEHOLDER"))
        p.sales[year]=rec
        entry.update(result="CLEARED",decision_reference=decision.id,transaction=rec.transaction_id)
        self.offers.append(entry)
        return rec

    def close(self,year,projects,k):
        if k is not None:
            for p in projects.values():
                if p.node in k.colonies:
                    self.now[p.definition["material_family"]]["unsold_stock"]+=k.colonies[p.node].resource_inventory
        for f,row in self.now.items():
            assert F(row["demand"])==F(row["sold"])+F(row["remaining"])
            # Uniform posted price for all completed sales. No sale means no realized price.
            row["realized_price"]=row["price"] if row["sold"] else None
            self.rows.append({k:(str(v) if isinstance(v,D) else v) for k,v in row.items()})
            # Classify the still unmet demand that was actually offered but unpaid.
            # Offers can overlap the same demand; count each unit of annual demand only once.
            lost=min(F(row["remaining"]),self.shortfalls[f])
            self.cash_audit.append(dict(year=year,family=f,gross_unpaid_offer=str(self.shortfalls[f]),
                lost_for_funds=str(lost),remaining_after_funds=str(F(row["remaining"])-lost)))
        self.previous=self.now

    def observation(self,f,q):
        prev=self.previous[f]
        extra={}
        if trade.on(self.spec,"TR"):
            earth=max(F(),F(prev["demand"])-F(prev["offered"]))
            n=F(q);base=min(n,earth*n/(F(prev["offered"])+n)) if earth and n else F()
            combined=self.forecast(f,q)
            extra=dict(settlement_demand=str(self.trade_previous.get(f,0)),earth_only_extra_sales=str(base),settlement_extra_sales=str(combined-base))
        return dict(market_family=f,market_increment=str(q),market_year=prev["year"],market_produced=str(prev["produced"]),market_sold=str(prev["sold"]),
                    market_stock=str(prev["unsold_stock"]),market_price=str(prev["price"]),
                    market_realized_price=None if prev["realized_price"] is None else str(prev["realized_price"]),
                    market_remaining=str(prev["remaining"]),market_demand=str(prev["demand"]),
                    market_offered=str(prev["offered"]),expected_extra_sales=str(self.forecast(f,q)),**extra)
