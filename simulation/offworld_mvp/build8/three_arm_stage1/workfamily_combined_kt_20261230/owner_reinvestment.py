"""Annual owner investment decision, using the existing project selector."""
from collections import defaultdict, Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from offworld_kernel.model import TxPurpose
from offworld_kernel.mvp_state import ActionKind
import physical_place as pp
import expansion as ex
import local_demand as local
import settlement_trade as trade

REASONS = ("not_affordable", "payback_test", "share_limit", "no_deposit", "annual_start_limit", "other")
def total(xs): return sum(xs, D(0))
def group(p): return p.owner_destination["owner_id"], p.body
def ck(c): return ex.ckey(c)

class OwnerMixin:
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        self.owner_on = self.spec["owner_reinvestment_enabled"]
        self.owner_share = D(self.spec["owner_reinvestment_share"])
        self.owner_payback = self.spec["max_payback_years"]
        assert 0<=self.owner_share<=1
        assert self.owner_payback is None or D(self.owner_payback)>0
        self.owner_lots = defaultdict(list)
        self.owner_decisions=[];self.owner_yearly=[];self.owner_cash=[]
        self.owner_funded=[];self.owner_approved={}

    def body_accounts(self):
        accounts={}
        for p in self.project_states.values():
            accounts[p.cash]=p.body;accounts[p.reinvestment]=p.body
            aid=self.reserve_account(p.body,p.sponsor)
            accounts[aid]=p.body
        if hasattr(self,"local"): accounts.update(self.local.owned)
        return accounts

    def body_balances(self,k,accounts):
        result=defaultdict(F)
        for aid,body in accounts.items():
            if aid in k.state.accounts:result[body]+=F(k.state.accounts[aid].balance)
        return result

    def on_year(self,year,k,rows):
        self.owner_approved={};self.owner_selected=set()
        self.owner_reasons=Counter();self.union_reasons=Counter()
        self.owner_current={}
        self.owner_sources=defaultdict(list)
        self.owner_paid=D(0)
        self.owner_old_balances={}
        for p in self.project_states.values():
            balance=k.state.accounts[p.reinvestment].balance
            self.owner_old_balances[p.reinvestment]=balance
            if self.owner_on:
                assert total(x["remaining"] for x in self.owner_lots[p.reinvestment])==balance
                # The pre-existing second operating-year debit has priority.
                owed=p.family_value("quantity_per_operation")*p.family_value("unit_opex") if year==p.offset_year("operation_year_2") and k.resources[p.resource].remaining else D(0)
                usable=balance-owed if balance>=owed else D(0)
                self.owner_sources[group(p)].append((p.project,p.reinvestment,balance,usable))
        opening=self.body_balances(k,self.body_accounts())
        first=len(k.state.transactions)
        super().on_year(year,k,rows)
        mapping=self.body_accounts();closing=self.body_balances(k,mapping)
        inbound=defaultdict(F);outbound=defaultdict(F)
        reinvest={p.reinvestment:p for p in self.project_states.values()}
        credits=D(0);scheduled=D(0);actual_spend=D(0)
        valid_spends={x["transaction"] for x in self.owner_funded if x["year"]==year}
        growth_spends={z["transaction"] for a in getattr(self,"additions",[]) if a["year"]==year for z in a["debits"]}
        self.owner_paid+=total(D(z["amount"]) for a in getattr(self,"additions",[]) if a["year"]==year for z in a["debits"])
        valid_spends.update(growth_spends)
        for tx in k.state.transactions[first:]:
            a,b=mapping.get(tx.source_account),mapping.get(tx.destination_account)
            q=F(tx.amount)
            if a!=b:
                if a is not None:outbound[a]+=q
                if b is not None:inbound[b]+=q
            if tx.destination_account in reinvest:
                credits+=D(tx.amount)
                if self.owner_on:self.owner_lots[tx.destination_account].append(dict(receipt=tx.id,remaining=D(tx.amount)))
            if tx.source_account in reinvest:
                if tx.id in valid_spends:actual_spend+=D(tx.amount)
                else:scheduled+=D(tx.amount)
                if self.owner_on:
                    needed=D(tx.amount);lots=self.owner_lots[tx.source_account]
                    while needed:
                        assert lots,("missing receipt",tx.id)
                        lot=lots[0];take=min(needed,lot["remaining"]);needed-=take;lot["remaining"]-=take
                        if not lot["remaining"]:lots.pop(0)
        assert actual_spend==self.owner_paid
        residual_total=F(0)
        for b in self.bodies:
            residual=inbound[b]-outbound[b]-closing[b]+opening[b]
            self.owner_cash.append(dict(year=year,body=b,opening=str(opening[b]),inflow=str(inbound[b]),outflow=str(outbound[b]),closing=str(closing[b]),residual=str(residual)))
            residual_total+=residual
            if residual:raise AssertionError(("OWNER_BODY_CONSERVATION",year,b,str(residual)))
        assert residual_total==0
        stranded=total(k.state.accounts[aid].balance for aid in reinvest)
        for aid in reinvest:
            if self.owner_on:assert total(x["remaining"] for x in self.owner_lots[aid])==k.state.accounts[aid].balance
        assert F(total(self.owner_old_balances.values()))+F(credits)-F(scheduled)-F(actual_spend)==F(stranded)
        self.owner_yearly.append(dict(year=year,stranded_balance=str(stranded),reinvestment_received=str(credits),scheduled_reinvestment_spent=str(scheduled),owner_reinvestment_spent=str(actual_spend),residual=str(residual_total),
            **{"owner_rejected_"+r:self.owner_reasons[r] for r in REASONS},**{"rejected_"+r:self.union_reasons[r] for r in REASONS}))

    def _policy_filter(self,k,candidates,year):
        if not self.enabled:return super()._policy_filter(k,candidates,year)
        represented=set()
        # Evaluate the inherited further candidate for each commissioned original.
        for c in candidates:
            if ex.kind(c)!="FURTHER":continue
            p=c["state"];parent=self.project_states[(p.body,p.sponsor)]
            key=group(parent);represented.add(key)
            if not self.owner_on:continue
            sources=self.owner_sources[key]
            balance=total(x[2] for x in sources);usable=total(x[3] for x in sources)
            available=balance*self.owner_share
            commitment=D(c["commitment"])
            margin=F(p.family_value("quantity_per_operation"))*(F(p.family_value("unit_sale_price"))-F(p.family_value("unit_opex")))
            obs=self.market.observation(self.book.key(p)[1],p.family_value("quantity_per_operation")) if self.spec.get("owner_market",False) else {}
            if obs:margin=F(obs["expected_extra_sales"])*F(obs["market_price"])-F(p.family_value("quantity_per_operation"))*F(p.family_value("unit_opex"))
            if pp.enabled(self.spec,"FREIGHT"):margin-=F(obs["expected_extra_sales"] if obs else p.family_value("quantity_per_operation"))*F(pp.freight(p.body,year))
            if self.spec["A"]:margin-=F(commitment)*F(self.spec["maintenance_rate"])
            if obs and trade.on(self.spec,"TR"):
                freight=pp.enabled(self.spec,"FREIGHT");opex=F(p.family_value("quantity_per_operation"))*F(p.family_value("unit_opex"))
                maintenance=F(commitment)*F(self.spec["maintenance_rate"]) if self.spec["A"] else F()
                margin=trade.forecast_revenue(obs,p.body,year,freight)-opex-maintenance
                obs.update(trade.settlement_eligibility(obs,p.body,year,opex,maintenance,commitment,self.owner_payback,freight))
            payback=F(commitment)/margin if margin>0 else None
            reason=None
            if self.owner_payback is not None and (payback is None or payback>F(self.owner_payback)):reason="payback_test"
            elif usable<commitment:reason="not_affordable"
            elif available<commitment:reason="share_limit"
            row=dict(year=year,owner=key[0],body=key[1],sponsor=p.sponsor,candidate=p.project,family=p.definition["material_family"],balance=str(balance),share_available=str(available),usable=str(usable),commitment=str(commitment),annual_margin=str(margin),payback_years=str(payback) if payback is not None else "NONPOSITIVE_MARGIN",result="REJECTED" if reason else "ELIGIBLE",reason=reason)
            row.update(obs)
            self.owner_current[ck(c)]=row
            if reason:self.owner_reasons[reason]+=1
            else:self.owner_approved[ck(c)]=(key,commitment)
        for key,p in self.project_states.items():
            if len(key)!=2 or not any(x["stage"]=="COMMISSIONED" for x in p.physical):continue
            g=group(p)
            if g in represented:continue
            # A completed study with no remaining found-family deposit generates no candidate.
            if any(self.book.balance[(p.body,f)]>0 for f in self.study_views[(p.body,p.sponsor)][0]["families_found"]):continue
            self.union_reasons["no_deposit"]+=1
            if self.owner_on:
                sources=self.owner_sources[g];balance=total(x[2] for x in sources)
                self.owner_reasons["no_deposit"]+=1
                self.owner_decisions.append(dict(year=year,owner=g[0],body=g[1],sponsor=p.sponsor,candidate=None,family=None,balance=str(balance),share_available=str(balance*self.owner_share),usable=str(total(x[3] for x in sources)),commitment=None,annual_margin=None,payback_years=None,result="REJECTED",reason="no_deposit"))
        # Union counts distinguish a failed owner test from a project still
        # affordable through the inherited owner-return route.
        eligible={}
        for c in candidates:
            _,money=self.funds(k,c)
            if money>=D(c["commitment"]):eligible[ck(c)]=c
            else:
                row=self.owner_current.get(ck(c))
                self.union_reasons[(row["reason"] if row and row["reason"] else "not_affordable")]+=1
        selected=super()._policy_filter(k,candidates,year)
        self.owner_selected={ck(c) for c in selected}
        for key,c in eligible.items():
            if key in self.owner_selected:continue
            reason="annual_start_limit" if any(w["sponsor"]==c["sponsor"] for w in selected) else "other"
            self.union_reasons[reason]+=1
            if key in self.owner_approved:
                self.owner_current[key].update(result="REJECTED",reason=reason);self.owner_reasons[reason]+=1
        # All rows stay in the checkpoint and are written on successful completion.
        self.owner_decisions.extend(self.owner_current.values())
        return selected

    def owner_selector_cap(self,sponsor):
        return total(amount for key,(group_key,amount) in self.owner_approved.items() if key[1]==sponsor)

    def funds(self,k,c):
        if ck(c) in self.owner_approved:
            key,amount=self.owner_approved[ck(c)]
            return self.reserve_account(c["body"],c["sponsor"]),amount
        return super().funds(k,c)

    def _start_proposal(self,k,candidate,year):
        key=ck(candidate)
        if key not in self.owner_approved:
            ok=super()._start_proposal(k,candidate,year)
            if not ok:self.union_reasons["other"]+=1
            return ok
        p=candidate["state"];g,amount=self.owner_approved[key]
        # The bridge is a finite-decimal sum/difference, not a rounding
        # operation. Align all operand places and allow carry digits exactly.
        budget=k.state.accounts["route1:budget:"+p.sponsor].balance
        values=[budget,amount,D(candidate["mission_model_currency"]),p.value("physical_construction_cost"),p.value("operating_float")]
        values.extend(x[2] for x in self.owner_sources[g])
        precision=max(x.adjusted() for x in values)-min(x.as_tuple().exponent for x in values)+len(str(len(values)))+1
        with localcontext() as ctx:
            ctx.prec=max(ctx.prec,precision)
            return self._fund_owner(k,candidate,year,key,p,g,amount)

    def _fund_owner(self,k,candidate,year,key,p,g,amount):
        row=self.owner_current[key]
        if k.state.accounts["earth_market"].balance<D(p.definition["buyer"]["endowment"]):
            row.update(result="REJECTED",reason="other")
            self.owner_reasons["other"]+=1;self.union_reasons["other"]+=1
            return False
        assert self.book.balance[self.book.key(p)]>0
        assert g==group(self.project_states[(p.body,p.sponsor)])
        assert amount<=D(row["share_available"])
        needed=amount;plan=[]
        for pid,aid,balance,usable in self.owner_sources[g]:
            if not needed:break
            take=min(needed,usable)
            if not take:continue
            assert k.state.accounts[aid].balance==balance
            remaining=take;receipts=[]
            for lot in self.owner_lots[aid]:
                q=min(remaining,lot["remaining"]);remaining-=q
                if q:receipts.append(dict(receipt=lot["receipt"],amount=str(q)))
                if not remaining:break
            assert remaining==0
            plan.append((pid,aid,take,receipts));needed-=take
        assert needed==0
        parents=tuple([candidate["parent"],candidate["review"]["observation_id"],candidate["receipt"]["disbursement_id"]]+[x["receipt"] for _,_,_,rs in plan for x in rs])
        event=k.event(year,p.sponsor,ActionKind.AUTHORIZE_ACTIVITY,"OWNER_REINVESTMENT_DECISION",
            (p.project,candidate["parent"],p.body,p.definition["material_family"],g[0]),parents)
        p.definition["expansion_decision"]=event.id
        budget="route1:budget:"+p.sponsor
        old=k.state.accounts[budget].balance
        used=[]
        for pid,aid,take,receipts in plan:
            tx=k.transfer(year,aid,budget,take,TxPurpose.OTHER_INVESTMENT,parent_ids=(event.id,*[x["receipt"] for x in receipts]))
            item=dict(year=year,owner=g[0],body=g[1],sponsor=p.sponsor,project_id=p.project,source_project=pid,source_account=aid,amount=str(take),transaction=tx.id,decision_reference=event.id,receipts=receipts)
            self.owner_funded.append(item);used.append(item)
        assert total(D(x["amount"]) for x in used)==amount
        # Bypass only the earlier earmark funding wrapper; retain the existing
        # schedule alignment, mission payment, buyer allocation and lifecycle.
        ok=super(ex.SiteCampaign,self)._start_proposal(k,candidate,year)
        assert ok and p.owner_destination["owner_id"]==g[0]
        assert k.state.accounts[budget].balance==old,("owner bridge residual",year,p.project,str(k.state.accounts[budget].balance-old))
        self.owner_paid+=amount
        self.serial[(p.body,p.sponsor)]+=1
        self.expansions.append(dict(year=year,body=p.body,sponsor=p.sponsor,project_id=p.project,parent_project=candidate["parent"],
            family=p.definition["material_family"],owner=g[0],owner_type=p.owner_destination["owner_type"],decision_reference=event.id,
            study_observation=candidate["review"]["observation_id"],study_receipt=candidate["receipt"]["disbursement_id"],
            funding_transaction=used[0]["transaction"],funding_receipts=used,total_commitment=str(amount),earmarked_spent="0",owner_reinvestment_spent=str(amount)))
        row.update(result="FUNDED",reason=None,decision_reference=event.id)
        self.reconcile(k,p.sponsor,year)
        self.audit_blocked(k,candidate,year)
        return True

class OwnerCampaign(OwnerMixin,local.DemandCampaign):pass
class ControlCampaign(OwnerMixin,ex.SiteCampaign):pass
