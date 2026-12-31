"""Shared authored deposits and receipt-funded site-led expansion, on copied campaign."""
from collections import defaultdict, Counter
from decimal import Decimal as D
from fractions import Fraction as F
from copy import deepcopy
import run_case as r
import run_life as life
import run_multi_project as m
import run_sweep as s
from study import select_family, VIEW_FIELDS
from offworld_kernel.model import AccountKind, TxPurpose
from offworld_kernel.mvp_state import ActionKind
from simulation.offworld_mvp.build8.three_arm_stage1.multi_project_rule_selection_kt_20261022.selection_rule import select_projects
from lifecycle import ProjectState

SETTINGS=r.CONFIG["step6"]
SPEC=None
def require(x,msg):
    if not x:raise ValueError(msg)
def material(f,amount):
    q=amount*F(f["quantity_per_operation"])
    ans=D(q.numerator)/D(q.denominator)
    require(F(ans)==q,"shared material quantity cannot be represented exactly")
    return ans
def ckey(c):return c.get("candidate_key",(c["body"],c["sponsor"]))
def rank(c):return D(c["commitment"]),c["eligibility_year"],c["roster_index"]
def kind(c):return "FURTHER" if "parent" in c else "FIRST"

class DepositBook:
    def __init__(self,source,table,growth):
        self.initial=SETTINGS["starting_deposit_units_by_run"][source]
        self.table=table;self.growth=F(growth)
        self.balance={};self.discovered=defaultdict(F);self.extracted=defaultdict(F);self.events=[]
        for body,fs in self.initial.items():
            require(set(fs)==set(table),"authored deposit family roster mismatch")
            for f,x in fs.items():
                require(material(table[f],F(x))==D(table[f]["recoverable"]),"authored starting deposit differs from Step 4 reserve")
    def reveal(self,view):
        for f in view["families_found"]:
            key=view["body"],f
            if key not in self.balance:
                n=F(self.initial[key[0]][f]);self.balance[key]=n
                self.events.append(dict(year=view["year"],body=key[0],family=f,action="STUDY_FOUND",units=str(n),
                    remaining_units=str(n),study_observation=view["observation_id"],study_receipt=view["study_receipt"]))
    def key(self,p):return p.body,p.definition["material_family"]
    def sync(self,p,k):
        key=self.key(p);f=self.table[key[1]]
        for other in self.campaign.project_states.values():
            if self.key(other)!=key:continue
            res=k.resources.get(other.resource)
            if res is None or res.remaining is None:continue
            # These are project-local mirrors of a SINGLE authored pool, not independent deposits.
            added=material(f,self.discovered[key])
            res.in_situ=D(f["in_situ"])+added
            res.accessible=D(f["accessible"])+added
            res.recoverable=D(f["recoverable"])+added
            res.remaining=material(f,self.balance[key])
    def draw(self,p,k,year,extraction):
        key=self.key(p);f=self.table[key[1]]
        q=F(extraction.actual_extracted)/F(f["quantity_per_operation"])
        require(0<q<=self.balance[key],"extraction exceeds shared known deposit")
        self.balance[key]-=q;self.extracted[key]+=q
        self.events.append(dict(year=year,body=key[0],family=key[1],action="EXTRACTION",project_id=p.project,
            extraction_event=extraction.extraction_event_id,units=str(q),remaining_units=str(self.balance[key])))
        if self.growth:
            self.balance[key]+=self.growth;self.discovered[key]+=self.growth
            self.events.append(dict(year=year,body=key[0],family=key[1],action="DISCOVERY",project_id=p.project,
                extraction_event=extraction.extraction_event_id,units=str(self.growth),remaining_units=str(self.balance[key])))
        require(self.balance[key]==F(self.initial[key[0]][key[1]])+self.discovered[key]-self.extracted[key],"shared deposit residual")
        self.sync(p,k)

class ExpandedLifecycle(s.SharedTreasuryLifecycle):
    def _construction(self,k,year):
        super()._construction(k,year)
        book=getattr(self.p,"deposit_book",None)
        if book and year==self.p.offset_year("construction_year_2"):
            book.sync(self.p,k)
            self.p.physical[-1]["remaining"]=str(k.resources[self.p.resource].remaining)
    def _operate(self,k,year,observation_id=None,admit_observation=False):
        book=getattr(self.p,"deposit_book",None)
        if book:
            key=book.key(self.p)
            require(k.resources[self.p.resource].remaining==material(book.table[key[1]],book.balance[key]),"stale shared reserve mirror")
        ex=super()._operate(k,year,observation_id,admit_observation)
        if book:book.draw(self.p,k,year,ex)
        return ex

class SiteCampaign(life.LifeCampaign):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.spec=SPEC
        self.enabled=SPEC["second_projects_enabled"]
        self.share=D(SPEC["local_reinvestment_share"])
        self.cost_share=D(SPEC["second_project_cost_share"])
        require(0<=self.share<=1 and self.cost_share>=0,"invalid share")
        require(SETTINGS["max_starts_per_sponsor_per_year"]==1,"inherited selector permits one start")
        self.book=DepositBook(SPEC["source"],self.scenario["material_families"],SPEC["discovery_units_per_operating_year"])
        self.book.campaign=self
        require(set(self.book.initial)==set(self.bodies),"authored deposit body roster mismatch")
        self.earmark_rows=[];self.expansions=[];self.selections=[];self.blocked=[]
        self.receipts_seen=set();self.lots=defaultdict(list);self.pooled=defaultdict(list);self.pooled_spending=[];self.eligible_since={};self.serial=Counter()
        self._selection_candidates=[]
    def review_completed(self,k,year):
        before=len(self.family_studies)
        super().review_completed(k,year)
        for view in self.family_studies[before:]: self.book.reveal(view)
    def reserve_account(self,b,sponsor):
        return "SITE_RETURN_RESERVE:"+b+":"+sponsor
    def _earmark(self,year,k):
        if not self.enabled:return
        delayed={(x["project"],x["receipt_tx"]):x for x in self.refill_rows}
        for p in self.project_states.values():
            for receipt in p.return_receipts:
                if receipt["kind"]!="owner":continue
                key=p.project,receipt["return_tx"]
                if key in self.receipts_seen:continue
                public=p.owner_destination["destination_kind"]=="country_treasury"
                if public and key not in delayed:continue
                total=D(delayed[key]["amount"] if public else receipt["amount"]);amount=total*self.share
                self.receipts_seen.add(key)
                common=dict(body=p.body,sponsor=p.sponsor,owner=p.owner_destination["owner_id"],project_id=p.project,year=year,return_tx=receipt["return_tx"],sale_tx=receipt["sale_tx"],refill_tx=delayed[key]["refill_tx"] if public else None)
                if total-amount:
                    self.pooled[p.sponsor].append(dict(common,earmark_tx=None,amount=str(total-amount),unspent=total-amount))
                if not amount:continue
                budget="route1:budget:"+p.sponsor
                aid=self.reserve_account(p.body,p.sponsor)
                if aid not in k.state.accounts:
                    # The agency holds appropriated country receipts as custodian; treasury identity stays unique.
                    k.add_account(aid,p.sponsor,k.state.accounts[budget].node_id,AccountKind.FUNDS)
                parents=[receipt["return_tx"],receipt["sale_tx"]]
                if public:parents.append(delayed[key]["refill_tx"])
                tx=k.transfer(year,budget,aid,amount,TxPurpose.OTHER_INVESTMENT,parent_ids=tuple(parents))
                lot=dict(body=p.body,sponsor=p.sponsor,owner=p.owner_destination["owner_id"],project_id=p.project,
                    year=year,return_tx=receipt["return_tx"],sale_tx=receipt["sale_tx"],
                    refill_tx=delayed[key]["refill_tx"] if public else None,earmark_tx=tx.id,amount=str(amount),unspent=amount)
                self.lots[(p.body,p.sponsor)].append(lot)
                self.earmark_rows.append({k:v for k,v in lot.items() if k!="unspent"})
    def _positive_a1_candidates(self,year):
        fresh=super()._positive_a1_candidates(year)
        if not self.enabled:return fresh
        for x in fresh:x["state"].deposit_book=self.book
        # Re-evaluate eligible further projects at the annual decision; discard stale deposit choices.
        for key,c in list(self.pending_candidates.items()):
            if kind(c)=="FURTHER":del self.pending_candidates[key]
        starts={x["project_id"]:x for x in self.started}
        for key,parent in list(self.project_states.items()):
            if len(key)!=2:continue # original site; all later projects at the body share its owner
            if not any(x["stage"]=="COMMISSIONED" for x in parent.physical):continue
            b,sp=parent.body,parent.sponsor
            view,_=self.study_views[(b,sp)]
            choices=[f for f in view["families_found"] if (self.book.balance[(b,f)]>=1 if self.spec["A"] else self.book.balance[(b,f)]>0)]
            if not choices:continue
            selected=select_family(dict(view,families_found=choices),self.scenario["material_families"])
            serial=self.serial[(b,sp)]+1
            identity=(b,sp,serial)
            eligible=self.eligible_since.setdefault((identity,selected),year)
            usd,source=self.main_quotes[b]
            price=usd/D(self.scenario["price_inputs"]["usd_per_model_currency"])*self.cost_share if self.conversion else D(0)
            self.expansion_suffix=f":FURTHER:{serial}"
            self.expansion_family=selected
            try:d=self._definition(b,sp,parent.executor,eligible)
            finally:del self.expansion_suffix;del self.expansion_family
            state=ProjectState(d,self.scenario["material_families"]);state.deposit_book=self.book
            start=starts[parent.project]
            receipt=next(x for x in self.receipts if x["disbursement_id"]==start["study_receipt"])
            review=next(x for x in self.studies if x["observation_id"]==view["observation_id"])
            require(review["result"]=="SUPPORTS_ADVANCE" and review["sponsor"]==sp,"invalid original study")
            fresh.append(dict(body=b,sponsor=sp,executor=parent.executor,eligibility_year=eligible,
                roster_index=self.body_index[b],mission_usd=str(usd*self.cost_share),mission_model_currency=str(price),source=source,
                commitment=str(price+state.value("physical_construction_cost")+state.value("operating_float")),state=state,
                review=review,receipt=receipt,family_status="STUDY_FINDING",candidate_key=identity,parent=parent.project))
        return fresh
    def reconcile(self,k,sp,year):
        # Untagged budget is spent first; if remaining cash is smaller than receipt inventory,
        # oldest unearmarked receipts were consumed by ordinary spending.
        lots=self.pooled[sp];balance=k.state.accounts["route1:budget:"+sp].balance
        need=sum((l["unspent"] for l in lots),D(0))-balance
        for l in lots:
            if need<=0:break
            take=min(l["unspent"],need)
            if take:
                l["unspent"]-=take;need-=take
                self.pooled_spending.append(dict(year=year,sponsor=sp,body=l["body"],return_tx=l["return_tx"],amount=str(take),purpose="ORDINARY_SPENDING"))
        require(sum((l["unspent"] for l in lots),D(0))<=balance,"pooled receipt balance exceeds real budget")
    def funds(self,k,c):
        sp=c["sponsor"];b=c["body"];aid=self.reserve_account(b,sp)
        if kind(c)=="FIRST":
            aid="route1:budget:"+sp
            return aid,k.state.accounts[aid].balance if aid in k.state.accounts else D(0)
        local=k.state.accounts[aid].balance if aid in k.state.accounts else D(0)
        pooled=sum((l["unspent"] for l in self.pooled[sp] if l["body"]==b),D(0))
        return aid,local+pooled
    def _policy_filter(self,k,candidates,year):
        if not self.enabled:
            selected=super()._policy_filter(k,candidates,year)
        else:
            eligible=[];mapping={};caps=defaultdict(D)
            for sp in self.requesters:self.reconcile(k,sp,year)
            seen_pools=set();loan_caps=defaultdict(D)
            import capital
            for c in candidates:
                aid,available=self.funds(k,c)
                if available<D(c["commitment"]):
                    offer=capital.mine_quote(self,k,year,c,available)
                    if not offer:continue
                    c["capital_loan_offer"]=offer
                    loan_caps[c["sponsor"]]=max(loan_caps[c["sponsor"]],D(offer["shortfall"]))
                else:c.pop("capital_loan_offer",None)
                q=c["review"]
                record=dict(body=c["body"],sponsor=c["sponsor"],eligibility_year=c["eligibility_year"],roster_index=c["roster_index"],
                    reviewed_result=q["result"],review_status=q["review"],quoted_price_usd=c["mission_usd"],
                    quoted_price_model=c["mission_model_currency"],total_capital_commitment=c["commitment"])
                identity=(record["body"],record["sponsor"],record["eligibility_year"],record["roster_index"])
                require(identity not in mapping,"selector identity collision")
                mapping[identity]=c;eligible.append(record)
                # Specific-source affordability was already checked; this is the real sum of eligible candidate funding pools.
                sp=c["sponsor"]
                if sp not in seen_pools:
                    seen_pools.add(sp)
                    caps[sp]=k.state.accounts["route1:budget:"+sp].balance+sum((a.balance for aid,a in k.state.accounts.items() if aid.startswith("SITE_RETURN_RESERVE:") and aid.endswith(":"+sp)),D(0))
            if hasattr(self,'owner_selector_cap'):
                for sp in caps:caps[sp]+=self.owner_selector_cap(sp)
            for sp,a in loan_caps.items():caps[sp]+=a
            selected_rows,ties=select_projects(eligible,caps)
            selected=[mapping[(x["body"],x["sponsor"],x["eligibility_year"],x["roster_index"])] for x in selected_rows]
            self.last_policy_decisions=[]
            for sp in self.requesters:
                group=[c for c in candidates if c["sponsor"]==sp]
                if not group:continue
                winner=next((c for c in selected if c["sponsor"]==sp),None)
                self.last_policy_decisions.append(dict(year=year,sponsor=sp,outcome="SELECTED" if winner else "DEFERRED_NO_AFFORDABLE_ELIGIBLE_PROJECT",
                    selected_body=winner["body"] if winner else None,selected_kind=kind(winner) if winner else None,candidate_count=len(group),
                    rule="LOWEST_COMMITMENT_THEN_EARLIEST_YEAR_THEN_ROSTER_INDEX"))
                if winner is None:self.project_rows.append(dict(year=year,sponsor=sp,outcome="DEFERRED_NO_AFFORDABLE_ELIGIBLE_PROJECT",eligible_candidates=[x["body"] for x in group]))
            for tie in ties:self.ties.append(dict(year=year,**tie))
        self._selection_candidates=list(candidates)
        for winner in selected:
            self.selections.append(dict(year=year,sponsor=winner["sponsor"],body=winner["body"],kind=kind(winner),
                project_id=winner["state"].project,commitment=winner["commitment"],eligible_year=winner["eligibility_year"]))
        return selected
    def audit_blocked(self,k,winner,year):
        for c in self._selection_candidates:
            if c is winner or c["sponsor"]!=winner["sponsor"]:continue
            if c["review"]["result"]!="SUPPORTS_ADVANCE" or c["review"]["review"]!="ADVANCE":continue
            aid,balance=self.funds(k,c)
            if balance<D(c["commitment"]):continue
            if k.state.accounts["earth_market"].balance<D(c["state"].definition["buyer"]["endowment"]):continue
            self.blocked.append(dict(year=year,sponsor=c["sponsor"],body=c["body"],kind=kind(c),
                family=c["state"].definition["material_family"],project_id=c["state"].project,winner=winner["state"].project,
                commitment=c["commitment"],available_after_winner=str(balance)))
    def _start_proposal(self,k,candidate,year):
        if candidate.get("capital_loan_offer"):
            import capital
            p=candidate["state"];aid,available=self.funds(k,candidate);amount=D(candidate["commitment"])
            offer=capital.mine_quote(self,k,year,candidate,available)
            if not offer:return False
            budget="route1:budget:"+p.sponsor
            if kind(candidate)=="FURTHER":
                lots=self.lots[(p.body,p.sponsor)]+[l for l in self.pooled[p.sponsor] if l["body"]==p.body]
                needed=available;used=[]
                for lot in lots:
                    take=min(needed,lot["unspent"])
                    if take:
                        lot["unspent"]-=take;needed-=take
                        used.append(dict(project_id=lot["project_id"],return_tx=lot["return_tx"],sale_tx=lot["sale_tx"],refill_tx=lot["refill_tx"],earmark_tx=lot["earmark_tx"],amount=str(take)))
                require(needed==0,"loan expansion receipt ledger mismatch")
                earmarked=sum((D(x["amount"]) for x in used if x["earmark_tx"] is not None),D(0))
                ev=k.event(year,p.sponsor,ActionKind.AUTHORIZE_ACTIVITY,"SITE_EXPANSION_DECISION",(p.project,candidate["parent"],p.body,p.definition["material_family"]),(candidate["review"]["observation_id"],candidate["receipt"]["disbursement_id"]))
                p.definition["expansion_decision"]=ev.id
                tx=k.transfer(year,aid,budget,earmarked,TxPurpose.OTHER_INVESTMENT,parent_ids=(ev.id,)) if earmarked else None
            capital.issue(self,k,year,offer,budget,year+2)
            okay=super()._start_proposal(k,candidate,year)
            require(okay,"loan-selected project unexpectedly declined")
            capital.ledger(self)["loans"][p.project]["due_year"]=p.offset_year("construction_year_2")
            if kind(candidate)=="FURTHER":
                self.serial[(p.body,p.sponsor)]+=1
                self.expansions.append(dict(year=year,body=p.body,sponsor=p.sponsor,project_id=p.project,parent_project=candidate["parent"],family=p.definition["material_family"],owner=p.owner_destination["owner_id"],owner_type=p.owner_destination["owner_type"],decision_reference=ev.id,study_observation=candidate["review"]["observation_id"],study_receipt=candidate["receipt"]["disbursement_id"],funding_transaction=tx.id if tx else None,funding_receipts=used,total_commitment=str(amount),earmarked_spent=str(earmarked),loan=str(offer["shortfall"])))
            self.reconcile(k,p.sponsor,year)
            self.audit_blocked(k,candidate,year)
            return okay
        if not self.enabled or kind(candidate)=="FIRST":
            okay=super()._start_proposal(k,candidate,year)
            if okay:
                if self.enabled:self.reconcile(k,candidate["sponsor"],year)
                self.audit_blocked(k,candidate,year)
            return okay
        p=candidate["state"];aid,available=self.funds(k,candidate);amount=D(candidate["commitment"])
        if available<amount or k.state.accounts["earth_market"].balance<D(p.definition["buyer"]["endowment"]):return False
        require(self.book.balance[self.book.key(p)]>0,"attempted expansion of exhausted deposit")
        lots=self.lots[(p.body,p.sponsor)]+[l for l in self.pooled[p.sponsor] if l["body"]==p.body];needed=amount;used=[]
        for lot in lots:
            if not needed:break
            take=lot["unspent"] if lot["unspent"]<=needed else needed
            if take:
                lot["unspent"]-=take;needed-=take
                used.append(dict(project_id=lot["project_id"],return_tx=lot["return_tx"],sale_tx=lot["sale_tx"],
                    refill_tx=lot["refill_tx"],earmark_tx=lot["earmark_tx"],amount=str(take)))
        require(needed==0,"site-return receipt ledger mismatch")
        earmarked_used=sum((D(x["amount"]) for x in used if x["earmark_tx"] is not None),D(0))
        parents=tuple([candidate["parent"],candidate["review"]["observation_id"],candidate["receipt"]["disbursement_id"]]+[x["return_tx"] for x in used]+[x["earmark_tx"] for x in used if x["earmark_tx"] is not None])
        event=k.event(year,p.sponsor,ActionKind.AUTHORIZE_ACTIVITY,"SITE_EXPANSION_DECISION",
            (p.project,candidate["parent"],p.body,p.definition["material_family"]),parents)
        p.definition["expansion_decision"]=event.id
        tx=k.transfer(year,aid,"route1:budget:"+p.sponsor,earmarked_used,TxPurpose.OTHER_INVESTMENT,parent_ids=(event.id,*[x["earmark_tx"] for x in used if x["earmark_tx"] is not None])) if earmarked_used else None
        okay=super()._start_proposal(k,candidate,year)
        require(okay,"funded site expansion unexpectedly declined after commitment")
        self.serial[(p.body,p.sponsor)]+=1
        self.expansions.append(dict(year=year,body=p.body,sponsor=p.sponsor,project_id=p.project,parent_project=candidate["parent"],
            family=p.definition["material_family"],owner=p.owner_destination["owner_id"],owner_type=p.owner_destination["owner_type"],
            decision_reference=event.id,study_observation=candidate["review"]["observation_id"],study_receipt=candidate["receipt"]["disbursement_id"],
            funding_transaction=tx.id if tx else None,funding_receipts=used,total_commitment=str(amount),earmarked_spent=str(earmarked_used)))
        self.reconcile(k,p.sponsor,year)
        self.audit_blocked(k,candidate,year)
        return okay
    def on_year(self,year,k,rows):
        super().on_year(year,k,rows)
        self._earmark(year,k)
        for key,lots in self.lots.items():
            account=k.state.accounts.get(self.reserve_account(*key))
            require(sum((x["unspent"] for x in lots),D(0))==(account.balance if account else D(0)),"receipt/account residual")
        require(all(sum(1 for x in self.started if x["year"]==year and x["sponsor"]==sp)<=SETTINGS["max_starts_per_sponsor_per_year"] for sp in self.requesters),"sponsor start setting exceeded")
        k.assert_invariants()

