"""Independent exact annual reconciliation; never reruns the simulation."""
from audit_growth import H,cfg,load,write,show,F
from collections import defaultdict,Counter
from decimal import Decimal as D,localcontext
import json,sys
from fractions import Fraction
G=cfg["growth"]

def audit(name):
    d=H/"runs"/name
    ident=load(d,"input_identity.json")
    spec=ident["settings"]; table=ident["family_price_table"]
    report=load(d,next(d.glob("*_report.json*")).name.removesuffix(".gz"))
    years=range(report["year_range"][0],report["year_range"][1]+1)
    raw_offered=defaultdict(F);sale=defaultdict(F);production=defaultdict(F);offered=defaultdict(F);revenue=defaultdict(F);demand=defaultdict(F)
    traded=defaultdict(F)
    for p in report["non_ceres_chain"]:
        f=p["material_family"];stock=F()
        for e in p["physical"]:
            key=int(e["year"]),f
            if e["stage"]=="EXTRACTED":
                stock+=F(e["actual"]);production[key]+=F(e["actual"])
                assert stock==F(e["inventory"])
                raw_offered[key]+=stock
                if not spec["shared_demand"]:
                    offered[key]+=stock
                    demand[key]+=F(table[f]["demand_per_year"])
            elif e["stage"]=="TRADED":
                q=F(e["quantity"]);assert stock==F(e["inventory_before"]);stock-=q;assert stock==F(e["inventory_after"])>=0;traded[key]+=q
            elif e["stage"]=="SOLD":
                q=F(e["quantity"]);stock-=q;sale[key]+=q;revenue[key]+=F(e["revenue"])
                assert stock>=0
    opening_record=load(d,"earth_market_opening.json");initial=F(opening_record["balance"])
    balances={x["year"]:F(x["earth_market_balance_after_callback"]) for x in report["annual_diagnostics"] if "earth_market_balance_after_callback" in x}
    balances[years.start]=initial
    inflow=defaultdict(F)
    for x in report["annual_funding_transactions"]:
        inflow[x["posted_at_callback_year"]]+=F(x["amount"])
        assert x["transaction_id"]
    assert sum(inflow.values())==F(report["total_earth_inflow_model_currency"])
    account_rows=[];loss=defaultdict(F)
    added=load(d,"demand_records.json") if spec.get("demand_bundle") else {"purchases":[],"compute_years":[]}
    transport_out=defaultdict(F);compute_out=defaultdict(F)
    tr=load(d,"trade_records.json") if spec.get("trade_bundle",{}).get("TR") else {"sales":[]}
    trade_freight=defaultdict(F);funded_unmet=defaultdict(F)
    for r in tr.get("orders",[]):funded_unmet[r["year"],r["family"]]+=F(r["unfilled"])
    for a in added["purchases"]:
        if a["kind"]=="PROPELLANT":transport_out[a["year"]]+=F(a["amount"])
        assert a["transaction"] and a["decision_reference"]
    for a in added["compute_years"]:compute_out[a["year"]]+=F(a["revenue"])
    if spec["shared_demand"]:
        log=load(d,"market_offers.json");off_sales=defaultdict(F);remaining={}
        import physical_place as pp
        if pp.enabled(spec,"FREIGHT"):
            pp.QUOTES=load(H,"propulsion_quotes.json")
            if spec.get("capital_bundle",{}).get("LR"):pp.QUOTES.update(load(d,"capital_records.json")["quote_history"])
            account=load(d,"freight_account.json");balance=F(account["opening"]);txs={t["id"]:t for t in account["transactions"]};used=set()
            for item in tr["sales"]:
                amount=F(item["freight"]);trade_freight[item["year"]]+=amount
                if amount:
                    tx=txs[item["freight_transaction"]];used.add(tx["id"])
                    assert F(tx["amount"])==amount and item["decision"] in tx["parents"]
            previous=years.start
            for e in log:
                if e["result"]!="CLEARED":continue
                if e["year"]!=previous:
                    balance+=sum((trade_freight[y]-transport_out[y] for y in range(previous,e["year"])),F());previous=e["year"]
                u=F(pp.freight(e["body"],e["year"]));paid=F(e["freight_paid"])
                assert u==F(e["freight_unit"]) and paid==u*F(e["sold"])
                assert F(e["seller_net"])+paid==F(e["price"])*F(e["sold"])
                assert balance==F(e["freight_opening"]);balance+=paid;assert balance==F(e["freight_closing"])
                if paid:
                    t=txs[e["freight_transaction"]];used.add(t["id"])
                    assert F(t["amount"])==paid and t["year"]==e["year"] and t["destination"]==account["account"] and e["transaction"] in t["parents"] and e["project_id"] in t["parents"]
            balance+=sum((trade_freight[y]-transport_out[y] for y in range(previous,years.stop)),F())
            assert used==set(txs) and balance==F(account["closing"])
        byyear=defaultdict(list)
        for e in log:byyear[e["year"]].append(e)
        opening=initial
        for y in years:
            balance=opening+inflow[y]
            for e in byyear[y]:
                key=y,e["family"];q=F(e["sold"]);price=F(e["price"])
                requested=min(F(e["offered"]),F(e["remaining_before"]))
                if requested>q:
                    assert requested*price>balance
                    loss[key]+=requested-q
                assert q*price<=balance
                balance-=q*price
            assert balance==balances[y],(name,y,str(balance),str(balances[y]))
            assert compute_out[y]<=balance
            balance-=compute_out[y]
            account_rows.append(dict(year=y,account=opening_record["account"],
                shared_account_switch=spec["shared_earth_account"],mode="SHARED_EARTH_MARKET",
                opening=show(opening),inflow=show(inflow[y]),sales_paid=show(opening+inflow[y]-balance),closing=show(balance),residual="0"))
            opening=balance
        cash_rows=load(d,"market_cash_audit.csv")
        cash={(int(x["year"]),x["family"]):x for x in cash_rows}
        for e in log:
            key=e["year"],e["family"];offered[key]+=F(e["offered"]);off_sales[key]+=F(e["sold"])
            assert F(e["offered"])>=F(e["sold"]) and e["decision_reference"]
            if key in remaining:assert F(e["remaining_before"])==remaining[key]
            remaining[key]=F(e["remaining_before"])-F(e["sold"])
            if F(e["sold"]):assert e["decision_reference"] and e["transaction"] and e["result"]=="CLEARED"
        assert {k:v for k,v in off_sales.items() if v}=={k:v for k,v in sale.items() if v}
        assert {k:v for k,v in offered.items() if v}=={k:v for k,v in raw_offered.items() if v}
        rows=load(d,"market_yearly.csv")
        actual={(int(x["year"]),x["family"]):x for x in rows}
        assert len(actual)==len(rows)==len(years)*len(table)
        prior={};base={f:D(x["unit_sale_price"]) for f,x in table.items()}
        prec=json.loads((H/"settings.json").read_text())
    else:
        rows=[]
        opening=initial
        for y in years:
            closing=balances[y]
            account_rows.append(dict(year=y,account=opening_record["account"],
                shared_account_switch=False,mode="LEGACY_PROJECT_ENDOWMENTS",
                opening=show(opening),inflow=show(inflow[y]),sales_paid="",closing=show(closing),residual="NOT_APPLICABLE"))
            opening=closing
    write(d/"earth_account_yearly.csv",account_rows)
    forecasts=0
    if spec["owner_market"]:
        for x in load(d,"choices.json")+load(d,"owner_decisions.json"):
            if "expected_extra_sales" not in x:continue
            obs_prior=actual[int(x["market_year"]),x["market_family"]]
            if obs_prior is not None:
                for col,field in [("market_produced","produced"),("market_sold","sold"),("market_stock","unsold_stock"),("market_price","price"),("market_remaining","remaining"),("market_demand","demand"),("market_offered","offered")]:
                    assert F(x[col])==F(obs_prior[field])
            q=F(x["market_increment"])
            earth=max(F(),F(obs_prior["demand"])-F(obs_prior["offered"]))
            settlement=F(x.get("settlement_demand","0"))
            assert settlement==funded_unmet[int(x["market_year"]),x["market_family"]]
            unmet=earth+settlement
            if "earth_only_extra_sales" in x:
                earth_extra=min(q,earth*q/(F(obs_prior["offered"])+q)) if earth and q else F()
                assert F(x["earth_only_extra_sales"])==earth_extra
                assert F(x["settlement_extra_sales"])+earth_extra==F(x["expected_extra_sales"])
            expected=min(q,unmet*q/(F(obs_prior["offered"])+q)) if unmet>0 else F(0)
            assert F(x["expected_extra_sales"])==expected and x["market_year"]==x["year"]-1
            forecasts+=1
    stocks=defaultdict(F);annual=[]
    for y in years:
        for f,t in table.items():
            key=y,f;stocks[f]+=production[key]-sale[key]-traded[key]
            if spec["shared_demand"]:
                row=actual[key];p=spec["market_families"][f]
                with localcontext() as ctx:
                    ctx.prec=prec["flow_decimal_places"];ctx.rounding=prec["rounding"]
                    from growth3 import earth_growth
                    factor=earth_growth(spec,y,years.start)
                    qty=D(p["starting_quantity"])*(factor if factor is not None else (1+D(p["growth"]))**(y-years.start))
                    if f in prior and F(prior[f]["offered"]) and D(p["k"]):
                        base[f]*=(D(prior[f]["demand"])/D(prior[f]["offered"]))**D(p["k"])
                with localcontext() as ctx:
                    ctx.prec=prec["decimal_working_precision"]
                    idx=D(G["index_paths"][spec["price_index"]][f][str(y)])
                    price=base[f]*idx
                if D(p.get("e","0")):
                    with localcontext() as ctx:
                        ctx.prec=prec["flow_decimal_places"];ctx.rounding=prec["rounding"]
                        qty*=(D(t["unit_sale_price"])/price)**D(p["e"])
                assert F(qty)==F(row["demand"]) and F(price)==F(row["price"]),(key,qty,price,row)
                assert F(row["demand"])==F(row["sold"])+F(row["remaining"])
                for field,val in [("produced",production[key]),("sold",sale[key]),("offered",offered[key]),("unsold_stock",stocks[f]),("revenue",revenue[key])]:
                    assert F(row[field])==val,(key,field,row[field],str(val))
                if key in remaining:assert remaining[key]==F(row["remaining"])
                assert revenue[key]==sale[key]*F(row["price"])
                prior[f]=row
                lost=min(F(row["remaining"]),loss[key])
                remain=F(row["remaining"])-lost
                evidence=cash[key]
                assert F(evidence["gross_unpaid_offer"])==loss[key] and F(evidence["lost_for_funds"])==lost and F(evidence["remaining_after_funds"])==remain
                assert F(row["demand"])==F(row["sold"])+remain+lost
                annual.append(dict(row,run=name,market="SHARED",residual="0",physical_remaining=row["remaining"],remaining=show(remain),lost_for_funds=show(lost),gross_unpaid_offer=show(loss[key]),earth_account_balance=show(balances[y])))
            else:
                price=F(t["unit_sale_price"])*F(G["index_paths"][spec["price_index"]][f][str(y)])
                assert demand[key]>=sale[key] and revenue[key]==sale[key]*price
                annual.append(dict(year=y,family=f,demand=show(demand[key]),offered=show(offered[key]),produced=show(production[key]),sold=show(sale[key]),remaining=show(demand[key]-sale[key]),price=show(price),base_price=t["unit_sale_price"],unsold_stock=show(stocks[f]),revenue=show(revenue[key]),realized_price=show(price) if sale[key] else "",run=name,market="LEGACY_PROJECT",residual="0",physical_remaining=show(demand[key]-sale[key]),lost_for_funds="0",gross_unpaid_offer="0",earth_account_balance=show(balances[y])))
    write(d/"market_reconciled.csv",annual)
    summaries=[]
    for f in table:
        a=[x for x in annual if x["family"]==f]
        summaries.append(dict(family=f,first_price=a[0]["price"],last_price=a[-1]["price"],min_price=min((F(x["price"]) for x in a),default=F()),max_price=max(F(x["price"]) for x in a),peak_unsold=max(F(x["unsold_stock"]) for x in a),final_stock=a[-1]["unsold_stock"],total_sold=show(sum((F(x["sold"]) for x in a),F())),last_demand=a[-1]["demand"],last_supply=a[-1]["offered"],last_remaining=a[-1]["remaining"],total_lost_for_funds=show(sum((F(x["lost_for_funds"]) for x in a),F())),last_lost_for_funds=a[-1]["lost_for_funds"]))
    for x in summaries:
        for k,v in x.items():
            if isinstance(v,F):x[k]=show(v)
    checks=dict(shared_account_residuals=0 if spec["shared_demand"] else None,annual_family_cells=len(annual),owner_forecasts_checked=forecasts,demand_residuals=0,stock_residuals=0,price_differences=0,families=summaries)
    (d/"market_checks.json").write_text(json.dumps(checks,indent=2)+"\n")
    print(name,checks)

if __name__=="__main__":
    for n in sys.argv[1:]:audit(n)
