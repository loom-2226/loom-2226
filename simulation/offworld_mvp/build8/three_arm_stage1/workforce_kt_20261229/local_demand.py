"""Thin resident-demand feedback. All decision values are authored.
The population stays an expected-person stock, not the integer migration ledger."""
from collections import defaultdict,Counter
from decimal import Decimal as D, localcontext, ROUND_DOWN, ROUND_CEILING
from fractions import Fraction as F
from pathlib import Path
import csv,json
from offworld_kernel.model import NodeKind,AccountKind,TxPurpose
from offworld_kernel.mvp_state import ActionKind
import expansion as ex
import settlements as st

CONFIG=None
SPEC=None
DEMOGRAPHY=None
CLOCK=None

def dec(value):
    with localcontext() as ctx:
        ctx.prec=80
        return D(value.numerator)/D(value.denominator) if isinstance(value,F) else D(value)

def total(values):
    return sum((F(v) for v in values),F(0))

def textnum(x):
    return str(dec(x))

MIGRATION=None

class LocalEconomy:
    def __init__(self,bodies,clock,config,spec,demography):
        self.bodies=tuple(bodies)
        self.first,self.end=(int(clock[k]) for k in ("start_year","end_year"))
        self.config=config;self.spec=spec;self.demo=demography
        self.needs={n["need"]:n for n in config["needs"]}
        assert len(self.needs)==len(config["needs"])
        self.quantum=D(config["currency_quantum"]["value"])
        self.spend_share=D(config["household_local_spending_share"]["value"])
        self.levy=D(spec["local_investment_share"])
        self.site_share=D(spec["site_wage_share"]);self.supplier_share=D(spec["supplier_wage_share"])
        assert all(0<=v<=1 for v in (self.spend_share,self.levy,self.site_share,self.supplier_share))
        for n in self.needs.values():
            assert all(D(n[k])>0 for k in ("unit_price","capacity_per_module","cost_per_module"))
            assert int(n["build_years"])>0
            assert all(D(n[k])>=0 for k in ("annual_units_per_resident","jobs_per_used_capacity"))
        self.population={b:D(demography["initial_population"]) for b in bodies}
        self.founded=set();self.streak=Counter();self.housing=defaultdict(D)
        self.capacity=defaultdict(D);self.pending=[];self.projects=[]
        self.accounts={};self.owned={};self.external={};self.rows=[];self.need_rows=[]
        self.wages=defaultdict(D);self.levis=defaultdict(D)
        self.opening={};self.tx_start=0
        self.last_year=self.first-1
        self.arrival_rows=[]
        migration=spec.get("migration_response","0")
        self.migration_response=D(migration)
        self.workforce_fraction=D(spec.get("workforce_fraction",MIGRATION["workforce_fraction"]))
        assert 0<=self.migration_response<=1 and 0<self.workforce_fraction<=1

    def cash(self,k,aid):return k.state.accounts[aid].balance
    def money(self,amount):
        # Explicit indivisible currency denomination, not a conservation tolerance.
        return D(amount).quantize(self.quantum,rounding=ROUND_DOWN)
    def account(self,k,body,kind,qualifier="",account_kind=AccountKind.FUNDS):
        aid="local:"+body+":"+kind+(":"+str(qualifier) if qualifier else "")
        if aid not in k.state.accounts:
            node="settlement:"+body
            if node not in k.state.nodes:k.add_node(node,NodeKind.OFFWORLD)
            k.add_account(aid,"settlement:"+body,node,account_kind)
            self.owned[aid]=body
        return aid

    def initialize(self,k,campaign):
        # The external vendor is separate from the export buyer budget.
        buyer=campaign.scenario["project"]["buyer"]["account"]
        origin=k.state.accounts[buyer].node_id
        for b in self.bodies:
            self.accounts[b]=dict(household=self.account(k,b,"household"),
                investment=self.account(k,b,"investment"),suppliers={n:self.account(k,b,"supplier",n,AccountKind.SUPPLIER) for n in self.needs})
            outside="external-local-purchases:"+b
            k.add_account(outside,outside,origin,AccountKind.SUPPLIER)
            self.external[b]=outside

    def balances(self,k):
        sums={b:F(0) for b in self.bodies}
        for aid,b in self.owned.items():sums[b]+=F(self.cash(k,aid))
        return sums

    def begin(self,k,campaign,year):
        if not self.accounts:self.initialize(k,campaign)
        self.opening=self.balances(k)
        self.tx_start=len(k.state.transactions)
        self.wages=defaultdict(D);self.levis=defaultdict(D)
        # The inherited first clock year has no campaign callback.
        for y in range(self.last_year+1,year):
            self.empty_year(y)
        assert year==self.last_year+1

    def pay_wage(self,k,year,b,source,amount,kind,parents):
        amount=self.money(amount)
        if amount:
            a=self.accounts[b]
            tx=k.transfer(year,source,a["household"],amount,TxPurpose.OPEX,parent_ids=parents)
            self.wages[b,kind]+=amount
            levy=self.money(amount*self.levy)
            if levy:
                k.transfer(year,a["household"],a["investment"],levy,TxPurpose.LOCAL_REINVESTMENT,parent_ids=(tx.id,))
                self.levis[b]+=levy
        return amount

    def site_payroll(self,k,year,p,proceeds):
        sale=p.sales[year]
        return self.pay_wage(k,year,p.body,p.cash,proceeds*self.site_share,"site",(p.project,sale.transaction_id))

    def install(self,k,year,plan):
        """Adapted from methodology.execute_settlement_infrastructure: check
        committed cash, transfer CAPEX, increase capacity, emit causal record.
        Here capacity is a productive module, not habitat beds."""
        b,n=plan["body"],plan["need"]
        project=k.state.projects[plan["project_id"]]
        cost=D(plan["cost"]);q=D(plan["capacity"])
        assert year==plan["completion_year"] and plan["status"]=="BUILDING"
        assert self.cash(k,project.cash_account_id)==cost
        opening=self.capacity[b,n]
        tx=k.spend_capex(year,project.id,self.external[b],cost,plan["asset_id"],project.node_id,
            financing_origin_nodes=(project.node_id,))
        k.capitalize(plan["asset_id"],q)
        project.status="OPERATING"
        self.capacity[b,n]+=q
        assert self.capacity[b,n]-opening==q
        evt=k.event(year,"settlement:"+b,ActionKind.CONSTRUCT,"LOCAL_CAPACITY_INSTALLED",
            (plan["project_id"],n,str(q),tx.id),(plan["decision_reference"],))
        plan.update(status="INSTALLED",install_transaction=tx.id,install_event=evt.id,installed_year=year)

    def start_project(self,k,year,b,n,modules):
        cfg=self.needs[n];quantity=D(modules)*D(cfg["capacity_per_module"]);cost=D(modules)*D(cfg["cost_per_module"])
        inv=self.accounts[b]["investment"];owner="settlement:"+b
        pid="local-capacity:"+b+":"+n+":"+str(year)
        cash=self.account(k,b,"construction",n+":"+str(year),AccountKind.PROJECT_CASH)
        assert pid not in k.state.projects and self.cash(k,inv)>=cost
        k.add_project(pid,k.state.accounts[cash].node_id,cash,{owner:D(1)})
        event=k.event(year,owner,ActionKind.AUTHORIZE_ACTIVITY,"LOCAL_DEMAND_EXPANSION",
            (pid,n,str(quantity),str(cost)),())
        commitment=pid+":commitment"
        k.add_commitment(commitment,owner,pid,cost)
        tx=k.disburse(year,commitment,inv,cost)
        k.state.projects[pid].status="BUILDING"
        plan=dict(body=b,need=n,project_id=pid,owner=owner,start_year=year,
            completion_year=year+int(cfg["build_years"]),modules=modules,capacity=quantity,cost=cost,
            decision_reference=event.id,funding_transaction=tx.id,asset_id=pid+":asset",status="BUILDING")
        self.projects.append(plan);self.pending.append(plan)
        return quantity,cost

    def empty_year(self,year):
        for b in self.bodies:
            self.arrival_rows.append(dict(year=year,body=b,start=self.population[b],founders=D(0),arrivals=D(0),vacancies=D(0),housing_room=D(0),housing_limited=False))
            self.rows.append(dict(year=year,body=b,demand_enabled=True,residents=self.population[b],
                site_jobs=D(0),inherited_service_jobs=D(0),local_jobs=D(0),housing_capacity=D(0),
                founders=D(0),births=D(0),deaths=D(0),departures=D(0),required_import_tonnes=D(0),
                site_wages=D(0),local_wages=D(0),household_income=D(0),household_spending=D(0),household_outflow=D(0),
                local_investment=D(0),capacity_investment=D(0),construction_outflow=D(0),local_projects_started=0,
                site_projects_started=0,blocked_sites=0,local_projects_blocked=0,
                household_balance=D(0),investment_balance=D(0),supplier_balance=D(0),construction_balance=D(0),
                money_opening=D(0),money_in=D(0),money_out=D(0),money_closing=D(0),money_residual=D(0)))
            for n in self.needs:self.need_rows.append(dict(year=year,body=b,need=n,demand_enabled=True,
                demand=D(0),capacity=D(0),under_construction=D(0),unmet=D(0),delivered=D(0),undelivered=D(0),
                local_jobs=D(0),spending=D(0),new_capacity=D(0),capacity_started=D(0),unmet_after_commitment=D(0)))
        self.last_year=year

    def advance(self,k,campaign,year):
        # Complete earlier, fully funded construction. No new plan can deliver this year.
        completed=defaultdict(D);construction=defaultdict(D)
        for plan in self.pending:
            if plan["completion_year"]==year:
                self.install(k,year,plan)
                completed[plan["body"],plan["need"]]+=D(plan["capacity"])
                construction[plan["body"]]+=D(plan["cost"])
        self.pending=[p for p in self.pending if p["status"]=="BUILDING"]
        pending=defaultdict(D)
        for p in self.pending:pending[p["body"],p["need"]]+=D(p["capacity"])
        before_start={x["project_id"]:D(x["total_capital_commitment"]) for x in campaign.started}
        base=defaultdict(D)
        for p in campaign.project_states.values():
            asset=k.state.assets.get(p.asset)
            if asset is None or asset.kind.value!="PRODUCTIVE":continue
            if p.offset_year("construction_year_2")==year:self.housing[p.body]+=before_start[p.project]*D(self.demo["values"]["housing_capacity_per_capital"])
            if (p.offset_year("construction_year_2")==year and getattr(campaign,"operating",{}).get(p.project,"ACTIVE")=="ACTIVE") or year in p.sales:
                base[p.body]+=D(asset.capacity)*D(self.demo["inherited"]["staff_per_capacity"])
        starts=Counter(x["body"] for x in campaign.started if x["year"]==year)
        blocked=Counter(x["body"] for x in campaign.cash_blocks if x["year"]==year)
        body_rows={}
        for b in self.bodies:
            last=self.population[b];a=self.accounts[b]
            # Only previously earned household balance and this year's extractive payroll.
            budget=self.money(self.cash(k,a["household"])*self.spend_share)
            spending=D(0);jobs=D(0);newstarts=0;blocked_local=0;committed=D(0)
            local_payroll=[]
            for n,cfg in self.needs.items():
                with localcontext() as ctx:
                    ctx.prec=self.demo["decimal_working_precision"]
                    demand=last*D(cfg["annual_units_per_resident"])
                    cap=self.capacity[b,n];pnd=pending[b,n];gap=demand-cap-pnd
                    price=D(cfg["unit_price"])
                    # Actual delivered supply is physically/budget constrained, not a numerical clamp.
                    payable=self.money(min(demand,cap)*price)
                    paid=min(payable,budget)
                    delivered=paid/price
                    local_job=delivered*D(cfg["jobs_per_used_capacity"])
                if paid:
                    tx=k.transfer(year,a["household"],a["suppliers"][n],paid,TxPurpose.REVENUE,
                        parent_ids=("local-demand:"+b+":"+str(year)+":"+n,))
                    local_payroll.append((a["suppliers"][n],paid*self.supplier_share,(tx.id,)))
                    budget-=paid;spending+=paid
                jobs+=local_job
                # A funding decision uses the positive physical gap and existing settlement cash.
                # Defer to the next year when funds are not available; no duplicate in-flight supply.
                wanted=int((gap/D(cfg["capacity_per_module"])).to_integral_value(rounding=ROUND_CEILING)) if gap>0 else 0
                affordable=int(self.cash(k,a["investment"])//D(cfg["cost_per_module"]))
                modules=min(wanted,affordable)
                added=D(0)
                if modules:
                    added,cost=self.start_project(k,year,b,n,modules)
                    committed+=cost;newstarts+=1
                if wanted>modules:blocked_local+=1
                self.need_rows.append(dict(year=year,body=b,need=n,demand_enabled=True,demand=demand,
                    capacity=cap,under_construction=pnd,unmet=gap,delivered=delivered,undelivered=demand-delivered,
                    local_jobs=local_job,spending=paid,new_capacity=completed[b,n],capacity_started=added,
                    unmet_after_commitment=gap-added))
            # Spend the unallocated household balance outside the body, then pay
            # supplier wages and levy; that new household income is for next year.
            outward=self.cash(k,a["household"])
            if outward:k.transfer(year,a["household"],self.external[b],outward,TxPurpose.OPEX,parent_ids=("household-outflow:"+b+":"+str(year),))
            for source,amount,parents in local_payroll:self.pay_wage(k,year,b,source,amount,"local",parents)
            with localcontext() as ctx:
                ctx.prec=self.demo["decimal_working_precision"]
                v={key:D(value) for key,value in self.demo["values"].items()}
                quantum=D(1).scaleb(-self.demo["flow_decimal_places"])
                site=base[b];service=site*v["service_multiplier"]
                if site>D(self.demo["inherited"]["resident_jobs_threshold"]):self.streak[b]+=1
                else:self.streak[b]=0
                founders=D(0)
                if b not in self.founded and self.streak[b]==int(self.demo["inherited"]["resident_consecutive_years"]):
                    founders=site*v["founding_residents_per_base_job"];self.founded.add(b)
                P=last+founders
                J=site+service+jobs
                vacancies=max(D(0),J-self.workforce_fraction*P)
                room=max(D(0),self.housing[b]-P)
                job_room=vacancies/self.workforce_fraction
                arrivals=(self.migration_response*min(room,job_room)).quantize(quantum) if self.migration_response else D(0)
                pop,births,deaths,departures=st.demographic_step(last,founders+arrivals if self.migration_response else founders,self.housing[b],J,v,quantum)
                assert F(pop)==F(last)+F(founders)+F(arrivals)+F(births)-F(deaths)-F(departures)
                self.arrival_rows.append(dict(year=year,body=b,start=last,founders=founders,arrivals=arrivals,vacancies=vacancies,housing_room=room,
                    housing_limited=bool(self.migration_response and job_room>0 and room<=job_room)))
                self.population[b]=pop
                imports=pop*v["required_import_tonnes_per_person_year"]
            body_rows[b]=dict(year=year,body=b,demand_enabled=True,residents=pop,site_jobs=site,
                inherited_service_jobs=service,local_jobs=jobs,housing_capacity=self.housing[b],founders=founders,
                births=births,deaths=deaths,departures=departures,required_import_tonnes=imports,
                site_wages=self.wages[b,"site"],local_wages=self.wages[b,"local"],
                household_income=self.wages[b,"site"]+self.wages[b,"local"],household_spending=spending,
                household_outflow=outward,local_investment=self.levis[b],capacity_investment=committed,
                construction_outflow=construction[b],local_projects_started=newstarts,site_projects_started=starts[b],
                blocked_sites=blocked[b],local_projects_blocked=blocked_local,
                household_balance=self.cash(k,a["household"]),investment_balance=self.cash(k,a["investment"]),
                supplier_balance=dec(total(self.cash(k,x) for x in a["suppliers"].values())),
                construction_balance=dec(total(self.cash(k,p["project_id"] and k.state.projects[p["project_id"]].cash_account_id) for p in self.pending if p["body"]==b)))
        # Reconcile actual kernel transfers crossing the settlement-account boundary.
        # Exact rationals avoid quantizing a residual or silently passing one.
        incoming=defaultdict(F);outgoing=defaultdict(F)
        for tx in k.state.transactions[self.tx_start:]:
            src=self.owned.get(tx.source_account);dst=self.owned.get(tx.destination_account)
            if src==dst:continue
            if src is not None:outgoing[src]+=F(tx.amount)
            if dst is not None:incoming[dst]+=F(tx.amount)
        closing=self.balances(k);residuals=[]
        for b in self.bodies:
            residual=incoming[b]-outgoing[b]-(closing[b]-self.opening[b]);residuals.append(residual)
            row=body_rows[b]
            row.update(money_opening=dec(self.opening[b]),money_in=dec(incoming[b]),money_out=dec(outgoing[b]),
                money_closing=dec(closing[b]),money_residual=dec(residual))
            self.rows.append(row)
            if residual:print("LOCAL_CONSERVATION_FAILURE",year,b,str(dec(residual)),flush=True);raise AssertionError((year,b,str(residual)))
        assert sum(residuals,F(0))==0
        self.last_year=year
        k.assert_invariants()

class DemandCampaign(ex.SiteCampaign):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        self.local=LocalEconomy(self.bodies,CLOCK,CONFIG,SPEC,DEMOGRAPHY)
    def on_year(self,year,k,rows):
        import fast_runtime
        self.local.begin(k,self,year)
        fast_runtime.LOCAL_ECONOMY=self.local
        try:
            super().on_year(year,k,rows)
            self.local.advance(k,self,year)
        finally:fast_runtime.LOCAL_ECONOMY=None
