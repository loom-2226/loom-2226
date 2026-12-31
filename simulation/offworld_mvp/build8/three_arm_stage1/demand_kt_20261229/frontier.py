"""Frontier choices from public study results, mission quotes and last-year operations."""
from collections import defaultdict
from decimal import Decimal as D
from fractions import Fraction as F
import expansion as ex
import growth
import owner_reinvestment as owner

CONFIG=None
LADDER=None
THRESHOLD=None
QUOTES=None

class FrontierMixin:
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        self.frontier_log=[]
        self.discount_log=[]
        self.depot_log=[]
        self.node_log=[]
        self.nodes=set()
        self.prev_depots=set()
        self.holds={}
        assert set(LADDER["body_rung"])==set(self.bodies)

    def initial_frontier(self,year,k):
        from decision_records import record_year
        self.growth3_candidates=[];self.growth3_selected=set()
        record_year(self,k,year)
        for sp in self.requesters:
            self.frontier_log.append(dict(year=year,sponsor=sp,
                funds=str(k.state.accounts["route1:budget:"+sp].balance),target=None,
                candidate=None,study_reference=None,commitment=None,shortfall=None,
                hold=False,years_held=0,outcome="NO_CANDIDATE"))

    def _positive_a1_candidates(self,year):
        if self.spec.get("growth3",{}).get("T"):
            self.main_quotes={b:(D(q["price_usd"]),q) for b,q in QUOTES[str(year)].items()}
            for c in self.pending_candidates.values():
                if ex.kind(c)!="FIRST":continue
                usd,source=self.main_quotes[c["body"]]
                p=c["state"];price=usd/D(self.scenario["price_inputs"]["usd_per_model_currency"])
                c.update(mission_usd=str(usd),mission_model_currency=str(price),source=source,
                         commitment=str(price+p.value("physical_construction_cost")+p.value("operating_float")))
        return super()._positive_a1_candidates(year)

    def _policy_filter(self,k,candidates,year):
        discount_on=self.spec.get("frontier_D",False)
        saving_on=self.spec.get("frontier_S",False)
        if discount_on:
            factor=D(1)-D(CONFIG["D_share"])
            for c in candidates:
                # Fresh further candidates and persistent first candidates both
                # retain their own original, already converted mission quote.
                usd,price=c.setdefault("frontier_base_quote",(c["mission_usd"],c["mission_model_currency"]))
                rung=LADDER["body_rung"][c["body"]]
                applicable=rung-1 in self.prev_depots
                u,p=D(usd),D(price)
                if applicable:
                    u*=factor;p*=factor
                state=c["state"]
                c.update(mission_usd=str(u),mission_model_currency=str(p),
                         commitment=str(p+state.value("physical_construction_cost")+state.value("operating_float")))
                if applicable:
                    self.discount_log.append(dict(year=year,sponsor=c["sponsor"],body=c["body"],
                        candidate=state.project,study_reference=c["review"]["observation_id"],
                        source_rung=rung-1,destination_rung=rung,original_mission=str(price),
                        discounted_mission=str(p),commitment=c["commitment"]))
        occupied={p.body for p in self.project_states.values()}
        groups=defaultdict(list)
        for c in candidates:
            if ex.kind(c)=="FIRST" and c["body"] not in occupied:
                groups[c["sponsor"]].append(c)
        selected_targets={}
        for sp in self.requesters:
            money=k.state.accounts["route1:budget:"+sp].balance
            c=min(groups[sp],key=ex.rank) if groups[sp] else None
            target=ex.ckey(c) if c else None
            prior,held=self.holds.get(sp,(None,0))
            if target!=prior:held=0
            cost=D(c["commitment"]) if c else None
            shortfall=(cost-money if cost>money else D(0)) if c else None
            hold=False
            outcome="NO_CANDIDATE" if not c else "OBSERVED"
            if c and saving_on:
                # Expiry is latched for this target until the target changes;
                # never renew a ten-year hold on the same candidate.
                if held>=CONFIG["S_years"]:
                    outcome="RELEASED"
                elif shortfall:
                    held+=1;hold=True;selected_targets[sp]=None;outcome="HOLD"
                else:
                    selected_targets[sp]=c;outcome="TARGET_AFFORDABLE"
            self.holds[sp]=(target,held)
            self.frontier_log.append(dict(year=year,sponsor=sp,funds=str(money),
                target=c["body"] if c else None,candidate=c["state"].project if c else None,
                study_reference=c["review"]["observation_id"] if c else None,
                commitment=str(cost) if c else None,shortfall=str(shortfall) if c else None,
                hold=hold,years_held=held,outcome=outcome))
        if saving_on:
            candidates=[c for c in candidates if c["sponsor"] not in selected_targets or selected_targets[c["sponsor"]] is c]
        from decision_records import candidate_records
        before=candidate_records(self,k,candidates,year)
        chosen=super()._policy_filter(k,candidates,year)
        self.growth3_candidates=before
        self.growth3_selected={c["state"].project for c in chosen}
        return chosen

    def on_year(self,year,k,rows):
        market=getattr(self,"market",None)
        first=len(market.offers) if market else 0
        super().on_year(year,k,rows)
        from decision_records import record_year
        record_year(self,k,year)
        family=CONFIG["depot_family"]
        by_project={p.project:p for p in self.project_states.values()}
        sales=defaultdict(list)
        if market:
            for offer in market.offers[first:]:
                if offer["family"]==family and F(offer["sold"])>0:
                    p=by_project[offer["project_id"]]
                    sales[p.body].append(offer)
        else:
            for p in by_project.values():
                if p.definition["material_family"]==family and year in p.sales:
                    rec=p.sales[year]
                    sales[p.body].append(dict(project_id=p.project,sold=str(rec.cleared_quantity),
                                              decision_reference=p.ids["sale_decision_prefix"]+str(year)))
        for b,offers in sales.items():
            quantity=sum((F(x["sold"]) for x in offers),F())
            if quantity>THRESHOLD and b not in self.nodes:
                self.nodes.add(b)
                self.node_log.append(dict(year=year,body=b,rung=LADDER["body_rung"][b],
                    quantity=str(quantity),projects=[x["project_id"] for x in offers],
                    decisions=[x["decision_reference"] for x in offers]))
        active=defaultdict(list)
        for p in by_project.values():
            if p.body not in self.nodes or p.definition["material_family"]!=family:continue
            for event in reversed(p.physical):
                if event["year"]<year:break
                if event["year"]==year and event["stage"]=="EXTRACTED" and F(event["actual"])>0:
                    active[LADDER["body_rung"][p.body]].append((p.body,p.project));break
        self.prev_depots=set(active)
        for rung,sites in sorted(active.items()):
            self.depot_log.append(dict(year=year,rung=rung,bodies=sorted({b for b,p in sites}),
                                       projects=[p for b,p in sites]))

class FrontierCampaign(FrontierMixin,growth.GrowthCampaign):
    pass

class FrontierControl(FrontierMixin,owner.ControlCampaign):
    pass
