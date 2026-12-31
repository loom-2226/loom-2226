"""Thin resident-demand feedback. All decision values are authored.
The population stays an expected-person stock, not the integer migration ledger."""
from collections import defaultdict,Counter
from decimal import Decimal as D, localcontext, ROUND_DOWN, ROUND_CEILING
from fractions import Fraction as F
from pathlib import Path
import csv,json
from offworld_kernel.model import NodeKind,AccountKind,TxPurpose
from offworld_kernel.mvp_state import ActionKind
import physical_place as pp
import habitat as hb
import expansion as ex
import demand as dbundle
import capital
import moneyloop as ml
import settlement_trade as trade
import workfamily as wf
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
ENGINE=None
BUNDLE=None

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
        if wf.active(spec,"WF"):
            self.groups={b:wf.Population(workers=self.population[b]) for b in bodies};self.spin_housing=defaultdict(D);self.workfamily_rows=[]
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
        self.wd=spec.get("WD",False)
        self.institutional=spec.get("J",False)
        self.paid_institutional=spec.get("X",False)
        self.inst_scale=D(spec.get("institutional_scale","0"))
        assert self.institutional==self.paid_institutional and self.inst_scale>=0
        self.inst_rows=[];self.inst_payments=[];self.sponsor_rows=[];self.housing_rows=[]
        self.housing_on=spec.get("housing_growth",False)
        self.programs={};self.program_rows=[];self.program_jobs={};self.program_decisions=[]
        self.program_wage=ENGINE["wage_per_job"] if ENGINE else "0"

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
        if trade.on(self.spec,"SI"):self.investment_opening={b:self.cash(k,self.accounts[b]["investment"]) for b in self.bodies}
        self.tx_start=len(k.state.transactions)
        self.loop_construction=defaultdict(D)
        self.sponsor_accounts={s:"route1:budget:"+s for s in campaign.requesters}
        self.sponsor_opening={s:F(self.cash(k,aid)) for s,aid in self.sponsor_accounts.items()}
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
        ml.construction(self,k,year,b,self.external[b],cost,tx.id)
        if trade.on(self.spec,"TR"):trade.construction(self,k,self.current_campaign,year,b,self.external[b],cost,tx.id,self.money(cost*ml.val(self,"construction_wage_share")) if ml.on(self,"C") else D(0))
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

    def grow_housing(self,k,year,b,last):
        K=self.housing[b];aid=self.accounts[b]["investment"]
        with localcontext() as ctx:
            ctx.prec=self.demo["decimal_working_precision"]
            if not K or last<=K*D(self.spec.get("housing_threshold",BUNDLE["occupancy_threshold"])):return
            quantum=D(1).scaleb(-self.demo["flow_decimal_places"])
            added=(K*D(self.spec.get("housing_rate",BUNDLE["housing_growth"]))).quantize(quantum)
            cost=(added*hb.cost(self.spec,b,last)/hb.housing_base(self.spec,BUNDLE["housing_capacity_per_capital"])).quantize(self.quantum,rounding=ROUND_CEILING) if hb.enabled(self.spec,"HK") else (added/hb.housing_base(self.spec,BUNDLE["housing_capacity_per_capital"])).quantize(self.quantum,rounding=ROUND_CEILING)
            available=self.cash(k,aid);paid=D(0);decision=None;transaction=None
            if added and available>=cost:
                event=k.event(year,"settlement:"+b,ActionKind.AUTHORIZE_ACTIVITY,"HOUSING_GROWTH",(b,str(K),str(added),str(cost)),())
                tx=k.transfer(year,aid,self.external[b],cost,TxPurpose.CAPEX,parent_ids=(event.id,))
                assert F(tx.amount)==F(cost) and event.id in tx.parent_ids
                self.housing[b]+=added;paid=cost;decision=event.id;transaction=tx.id
                dbundle.local_purchase(self,k,self.current_campaign,year,b,cost,tx.id) if dbundle.on(self.spec,"LC") or ml.on(self,"C") or trade.on(self.spec,"TR") else None
                assert F(self.housing[b])==F(K)+F(added)
            self.housing_rows.append(dict(year=year,body=b,opening_residents=last,capacity_before=K,requested_capacity=added,cost=cost,investment_available=available,paid=paid,capacity_after=self.housing[b],decision_reference=decision,transaction=transaction))

    def institutional_jobs(self,k,year,b,last,owners):
        # Opening population is known before the current demographic step.
        desired=last*D(ENGINE["body_type_jobs_per_resident"][MIGRATION["body_type"][b]])*self.inst_scale
        if capital.on(self.spec,'AG'):desired*=capital.job_factor(self.spec,last)
        wage=capital.wage(self,b)
        assert wage>0
        asset_count=sum(len(assets) for assets in owners.values())
        paid_total=D(0)
        for sponsor,assets in sorted(owners.items()):
            if not desired:continue
            # Allocate on asset count; currency denomination is inherited.
            obligation=F(desired)*F(wage)*len(assets)/asset_count
            due=self.money(dec(obligation))
            aid=self.sponsor_accounts[sponsor];available=self.cash(k,aid)
            amount=self.money(min(due,available))
            txid=None;decision=None
            if amount:
                event=k.event(year,sponsor,ActionKind.AUTHORIZE_ACTIVITY,"INSTITUTIONAL_WAGE",
                    (b,str(due),str(amount),*assets),tuple(assets))
                first=len(k.state.transactions)
                assert self.pay_wage(k,year,b,aid,amount,"institutional",(event.id,))==amount
                tx=k.state.transactions[first];txid=tx.id;decision=event.id
                assert tx.source_account==aid and tx.destination_account==self.accounts[b]["household"] and F(tx.amount)==F(amount) and event.id in tx.parent_ids
            paid_total+=amount
            self.inst_payments.append(dict(year=year,body=b,sponsor=sponsor,source_account=aid,destination_account=self.accounts[b]["household"],site_asset_count=len(assets),body_asset_count=asset_count,asset_ids=json.dumps(assets),obligation_exact=str(obligation),due=due,opening_cash=available,paid=amount,unpaid=due-amount,funded_jobs=amount/wage,transaction=txid,decision_reference=decision))
        funded=paid_total/wage
        if capital.on(self.spec,"WP"):funded=funded.quantize(D("1e-18"),rounding=ROUND_DOWN)
        assert 0<=funded<=desired
        self.inst_rows.append(dict(year=year,body=b,population_basis=last,requested_jobs=desired,funded_jobs=funded,unfunded_jobs=desired-funded,wages_paid=paid_total,site_asset_count=asset_count))
        return funded

    def prepay_existing(self,k,campaign,year):
        owners=defaultdict(lambda:defaultdict(list))
        for p in campaign.project_states.values():
            asset=k.state.assets.get(p.asset)
            if asset is not None and asset.kind.value=="PRODUCTIVE":
                owners[p.body][p.sponsor].append(p.asset)
        self.prepaid={}
        for b in self.bodies:
            with localcontext() as ctx:
                ctx.prec=self.demo["decimal_working_precision"]
                self.prepaid[b]=self.institutional_jobs(k,year,b,self.population[b],owners[b])

    def sponsor_reconcile(self,k,year):
        # Exact budget-account bridge, including wages, all receipts and all other debits.
        by_account={aid:s for s,aid in self.sponsor_accounts.items()}
        credits=defaultdict(F);debits=defaultdict(F);purposes=defaultdict(lambda:defaultdict(F))
        wages=defaultdict(F);blocked=Counter()
        for r in getattr(self.inst_payments,"tail",self.inst_payments):
            if r["year"]==year:
                wages[r["sponsor"]]+=F(r["paid"])
                blocked[r["sponsor"]]+=r["unpaid"]>0
        for tx in k.state.transactions[self.tx_start:]:
            if tx.destination_account in by_account:
                s=by_account[tx.destination_account];credits[s]+=F(tx.amount);purposes[s][tx.purpose.value]+=F(tx.amount)
            if tx.source_account in by_account:debits[by_account[tx.source_account]]+=F(tx.amount)
        for s,aid in self.sponsor_accounts.items():
            closing=F(self.cash(k,aid));opening=self.sponsor_opening[s]
            assert opening+credits[s]-debits[s]==closing,(year,s,opening,credits[s],debits[s],closing)
            self.sponsor_rows.append(dict(year=year,sponsor=s,opening=dec(opening),credits=dec(credits[s]),debits=dec(debits[s]),institutional_wages=dec(wages[s]),unpaid_body_count=blocked[s],closing=dec(closing),credit_purposes=json.dumps({k:str(dec(v)) for k,v in sorted(purposes[s].items())}),residual="0"))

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
            if ml.active(self):self.rows[-1].update(profit_return=D(0),idle_release=D(0),construction_payroll=D(0),construction_jobs=D(0),retail_payroll=D(0),retail_jobs=D(0))
            for n in self.needs:self.need_rows.append(dict(year=year,body=b,need=n,demand_enabled=True,
                demand=D(0),capacity=D(0),under_construction=D(0),unmet=D(0),delivered=D(0),undelivered=D(0),
                local_jobs=D(0),spending=D(0),new_capacity=D(0),capacity_started=D(0),unmet_after_commitment=D(0)))
            if ml.active(self):
                for r in self.need_rows[-len(self.needs):]:r.update(payroll_paid=D(0))
        self.last_year=year

    def advance(self,k,campaign,year):
        # Complete earlier, fully funded construction. No new plan can deliver this year.
        completed=defaultdict(D);construction=defaultdict(D)
        if trade.on(self.spec,"SI"):
            for record in trade.state(campaign)["pending"]:
                if record["kind"]=="MINE" and record["commission_year"]==year and record.get("installed"):
                    trade.construction(self,k,campaign,year,record["host"],record["construction_vendor"],D(record["total_cost"]),record["install_transaction"],D(record["construction_wages"]))
            trade.install_housing(self,k,campaign,year)
            trade.pay_rent(self,k,campaign,year)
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
        sponsors_by_body=defaultdict(lambda:defaultdict(list))
        for p in campaign.project_states.values():
            asset=k.state.assets.get(p.asset)
            if asset is None or asset.kind.value!="PRODUCTIVE":continue
            if self.institutional:sponsors_by_body[p.body][p.sponsor].append(p.asset)
            if p.offset_year("construction_year_2")==year:self.housing[p.body]+=hb.capacity(self.spec,p.body,p.value("physical_construction_cost") if pp.enabled(self.spec,"HOUSING") else before_start[p.project],self.demo["values"]["housing_capacity_per_capital"],D(1).scaleb(-self.demo["flow_decimal_places"]),self.population[p.body])
            if (p.offset_year("construction_year_2")==year and getattr(campaign,"operating",{}).get(p.project,"ACTIVE")=="ACTIVE") or year in p.sales:
                base[p.body]+=D(asset.capacity)*D(self.demo["inherited"]["staff_per_capacity"])
        starts=Counter(x["body"] for x in campaign.started if x["year"]==year)
        blocked=Counter(x["body"] for x in campaign.cash_blocks if x["year"]==year)
        body_rows={}
        for b in self.bodies:
            last=self.population[b];a=self.accounts[b]
            if self.housing_on:self.grow_housing(k,year,b,self.groups[b].workers+self.groups[b].native_families if wf.active(self.spec,"WF") else last)
            inst=D(0)
            if self.institutional:
                if self.spec.get("growth3",{}).get("P"):
                    inst=self.prepaid[b]
                else:
                    with localcontext() as ctx:
                        ctx.prec=self.demo["decimal_working_precision"]
                        inst=self.institutional_jobs(k,year,b,last,sponsors_by_body[b])
            # Prior household balance and this year's funded payroll.
            budget=self.money(self.cash(k,a["household"])*ml.share(self,last))
            old_supplier={n:self.cash(k,aid) for n,aid in a["suppliers"].items()} if ml.on(self,"A") else {}
            returned=released=retail_wages=D(0)
            spending=D(0);jobs=D(0);newstarts=0;blocked_local=0;committed=D(0)
            local_payroll=[]
            family_enabled=wf.active(self.spec,"WF")
            living_local=living_import=living_paid=D(0)
            if family_enabled:
                ws=wf.spec_cfg(self.spec);gp=self.groups[b]
                lc,ic=wf.annual_cost(ws,b,year);sc,sic=wf.annual_cost(ws,b,year,True)
                living_local=(gp.workers+gp.native_families)*lc+gp.spin_families*sc
                living_import=(gp.workers+gp.native_families)*ic+gp.spin_families*sic
            for n,cfg in self.needs.items():
                with localcontext() as ctx:
                    ctx.prec=self.demo["decimal_working_precision"]
                    demand=last*D(cfg["annual_units_per_resident"])
                    if family_enabled and n==ws["life_service_need"]:demand+=living_local/D(cfg["unit_price"])
                    cap=self.capacity[b,n];pnd=pending[b,n];gap=demand-cap-pnd
                    price=D(cfg["unit_price"])
                    # Actual delivered supply is physically/budget constrained, not a numerical clamp.
                    payable=self.money(min(demand,cap)*price)
                    paid=ml.sale(self,min(payable,budget))
                    delivered=paid/price
                    local_job=delivered*D(cfg["jobs_per_used_capacity"])
                    if paid and capital.on(self.spec,'AG'):local_job*=capital.job_factor(self.spec,last)
                    if paid and capital.on(self.spec,'WP'):local_job*=D(self.program_wage)/capital.wage(self,b)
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
                if ml.active(self):self.need_rows[-1].update(payroll_paid=self.money(paid*self.supplier_share))
            # Spend the unallocated household balance outside the body, then pay
            # supplier wages and levy; that new household income is for next year.
            if family_enabled and living_import:
                living_paid=trade.buy(self,k,campaign,year,b,a["household"],min(self.cash(k,a["household"]),self.money(living_import)),"LIVING")
            outward=self.cash(k,a["household"])
            if trade.on(self.spec,"TR") and outward:
                trade.buy(self,k,campaign,year,b,a["household"],self.money(outward*trade.val(self.spec,"household_trade_share")),"HOUSEHOLD")
                outward=self.cash(k,a["household"])
            if family_enabled:outward=D(0) # Unspent balances remain local; only actual imports are paid.
            if outward:k.transfer(year,a["household"],self.external[b],outward,TxPurpose.OPEX,parent_ids=("household-outflow:"+b+":"+str(year),))
            for source,amount,parents in local_payroll:
                got=self.pay_wage(k,year,b,source,amount,"local",parents)
                if ml.active(self):retail_wages+=got
                if ml.on(self,"A"):
                    n=next(n for n,aid in a["suppliers"].items() if aid==source)
                    with localcontext() as ctx:
                        ctx.prec=self.demo["decimal_working_precision"]
                        profit=amount/self.supplier_share-got
                    p,r=ml.return_profit(self,k,year,b,source,profit,old_supplier.pop(n),parents)
                    returned+=p;released+=r
            if ml.on(self,"A"):
                for n,old in old_supplier.items():
                    p,r=ml.return_profit(self,k,year,b,a["suppliers"][n],D(0),old,())
                    returned+=p;released+=r
            retail_jobs=jobs
            construction_jobs=self.loop_construction[b]*ml.val(self,"construction_jobs_per_currency") if ml.on(self,"C") else D(0)
            if ml.on(self,"C"):jobs+=construction_jobs
            with localcontext() as ctx:
                ctx.prec=self.demo["decimal_working_precision"]
                v={key:D(value) for key,value in self.demo["values"].items()}
                quantum=D(1).scaleb(-self.demo["flow_decimal_places"])
                site=base[b]+self.program_jobs.get(b,D(0));service=base[b]*v["service_multiplier"]
                if capital.on(self.spec,"WP"):
                    mine_jobs=(base[b]*D(self.program_wage)/capital.wage(self,b)).quantize(quantum,rounding=ROUND_DOWN)
                    site=mine_jobs+self.program_jobs.get(b,D(0));service=mine_jobs*v["service_multiplier"]
                if dbundle.on(self.spec,"CX"):site+=self.compute_jobs[b]
                if site>D(self.demo["inherited"]["resident_jobs_threshold"]):self.streak[b]+=1
                else:self.streak[b]=0
                founders=D(0)
                if b not in self.founded and self.streak[b]==int(self.demo["inherited"]["resident_consecutive_years"]):
                    founders=site*v["founding_residents_per_base_job"];self.founded.add(b)
                P=last+founders
                J=site+service+jobs+inst if self.institutional else site+service+jobs
                vacancies=max(D(0),J-self.workforce_fraction*P)
                room=max(D(0),self.housing[b]-P)
                job_room=vacancies/self.workforce_fraction
                potential=self.migration_response*min(room,job_room)
                arrivals=((potential*pp.pull(b,year) if potential and pp.enabled(self.spec,"PULL") else potential)*capital.pull(self,b)).quantize(quantum) if self.migration_response and capital.on(self.spec,'WP') else (potential*pp.pull(b,year) if potential and pp.enabled(self.spec,"PULL") else potential).quantize(quantum) if self.migration_response else D(0)
                capital.wage_end(self,campaign,b,year,vacancies,J)
                if family_enabled:
                    # Paid site/service work only, backed by actual site payroll.
                    old_site_service=site+service
                    paid_site=(self.wages[b,"site"]/D(self.program_wage)).quantize(quantum,rounding=ROUND_DOWN)
                    if old_site_service>paid_site and old_site_service:
                        site=(site*paid_site/old_site_service).quantize(quantum,rounding=ROUND_DOWN);service=(paid_site-site).quantize(quantum,rounding=ROUND_DOWN)
                    J=site+service+jobs+inst
                    payroll=self.wages[b,"site"]+self.wages[b,"local"]+self.wages[b,"institutional"]
                    wage=payroll/J if J else D(0)
                    native_cost=hb.cost(self.spec,b,last)/hb.housing_base(self.spec,BUNDLE["housing_capacity_per_capital"])
                    spin_cost=native_cost*D(ws["spin_cost_multiple"])
                    base_living=sum(D(x["annual_units_per_resident"])*D(x["unit_price"]) for x in self.needs.values())
                    savings=self.cash(k,a["household"])*D(ws["family_income_saving_share"])
                    gp,detail=wf.advance(ws,b,year,self.groups[b],self.housing[b],self.spin_housing[b],J,wage,base_living,native_cost,spin_cost,savings,self.migration_response,wf.migration_pull(self.spec,b,year,pp),v["base_birth_rate"],v["base_death_rate"],v["birth_crowding_slope"],v["death_crowding_slope"],v["leaving_share"],quantum,founders=founders)
                    self.groups[b]=gp
                    pop=gp.total;founders=detail["founders"];arrivals=detail["arrivals"];births=detail["births"];deaths=detail["deaths"];departures=detail["departures"]
                    fee=self.money(detail["family_savings_used"])
                    if fee:
                        ev=k.event(year,"settlement:"+b,ActionKind.AUTHORIZE_ACTIVITY,"FAMILY_HOME_PAYMENT",(b,str(fee)),())
                        k.transfer(year,a["household"],a["investment"],fee,TxPurpose.OTHER_INVESTMENT,parent_ids=(ev.id,))
                    vacancies=detail["job_room"];room=detail["native_room"]+detail["spin_room"];job_room=vacancies
                    detail.update(native_home_cost=native_cost,spin_home_cost=spin_cost,housing_paid=fee,living_local_due=living_local,living_import_due=living_import,living_import_paid=living_paid,paid_site_payroll=self.wages[b,"site"],paid_site_jobs=site+service,site_job_rate=D(self.program_wage),local_payroll=self.wages[b,"local"])
                    self.workfamily_rows.append(detail)
                else:
                    pop,births,deaths,departures=st.demographic_step(last,founders+arrivals if self.migration_response else founders,self.housing[b],J/self.workforce_fraction if self.wd else J,v,quantum)
                assert F(pop)==F(last)+F(founders)+F(arrivals)+F(births)-F(deaths)-F(departures)
                self.arrival_rows.append(dict(year=year,body=b,start=last,founders=founders,arrivals=arrivals,vacancies=vacancies,housing_room=room,
                    housing_limited=bool(self.migration_response and job_room>0 and room<=job_room)))
                self.population[b]=pop
                imports=pop*v["required_import_tonnes_per_person_year"]
            body_rows[b]=dict(year=year,body=b,demand_enabled=True,residents=pop,site_jobs=site,
                inherited_service_jobs=service,local_jobs=jobs,housing_capacity=self.housing[b]+(self.spin_housing[b] if family_enabled else D(0)),founders=founders,
                births=births,deaths=deaths,departures=departures,required_import_tonnes=imports,
                site_wages=self.wages[b,"site"],local_wages=self.wages[b,"local"],
                household_income=(self.wages[b,"site"]+self.wages[b,"local"]+self.wages[b,"institutional"] if self.institutional else self.wages[b,"site"]+self.wages[b,"local"]),household_spending=spending,
                household_outflow=outward,local_investment=self.levis[b],capacity_investment=committed,
                construction_outflow=construction[b],local_projects_started=newstarts,site_projects_started=starts[b],
                blocked_sites=blocked[b],local_projects_blocked=blocked_local,
                household_balance=self.cash(k,a["household"]),investment_balance=self.cash(k,a["investment"]),
                supplier_balance=dec(total(self.cash(k,x) for x in a["suppliers"].values())),
                construction_balance=dec(total(self.cash(k,p["project_id"] and k.state.projects[p["project_id"]].cash_account_id) for p in self.pending if p["body"]==b)))
            if ml.active(self):body_rows[b].update(profit_return=returned,idle_release=released,construction_payroll=self.loop_construction[b],construction_jobs=construction_jobs,retail_payroll=retail_wages,retail_jobs=retail_jobs)
        if trade.on(self.spec,"SI"):trade.invest(self,k,campaign,year,body_rows)
        if trade.active(self.spec):
            for b,row in body_rows.items():
                a=self.accounts[b]
                row.update(site_wages=self.wages[b,"site"],household_income=self.wages[b,"site"]+self.wages[b,"local"]+self.wages[b,"institutional"],household_balance=self.cash(k,a["household"]),investment_balance=self.cash(k,a["investment"]))
            if trade.on(self.spec,"TR"):campaign.market.trade_previous=campaign.market.trade_demand.copy()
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
        self.sponsor_reconcile(k,year)
        self.last_year=year
        k.assert_invariants()

class DemandCampaign(ex.SiteCampaign):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        self.local=LocalEconomy(self.bodies,CLOCK,CONFIG,SPEC,DEMOGRAPHY)
    def on_year(self,year,k,rows):
        import fast_runtime
        self.local.begin(k,self,year)
        capital.begin(self.local,self,year)
        if trade.on(self.spec,"SI"):trade.install_mines(self,k,year)
        self.local.capital_campaign=self
        fast_runtime.LOCAL_ECONOMY=self.local
        try:
            super().on_year(year,k,rows)
            feedback_opening=total(a.balance for a in k.state.accounts.values()) if self.spec.get("demand_bundle") else None
            dbundle.propellant(self.local,k,self,year)
            dbundle.housing_purchases(self.local,k,self,year)
            dbundle.compute(self.local,k,self,year)
            self.local.current_campaign=self
            self.local.advance(k,self,year)
            del self.local.current_campaign
            dbundle.country_year(self,year)
            capital.end(self.local,self,k,year)
            if feedback_opening is not None:
                assert total(a.balance for a in k.state.accounts.values())==feedback_opening,("DEMAND_FEEDBACK_MONEY",year)
        finally:fast_runtime.LOCAL_ECONOMY=None;del self.local.capital_campaign
