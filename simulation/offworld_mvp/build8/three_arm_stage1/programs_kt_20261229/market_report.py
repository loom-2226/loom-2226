from audit_growth import H,cfg,load,write,F,show
import json,sys,csv
runs=cfg["step6"]["runs"]
root=H/"runs"
rows=[];market=[];years=[];summaries=[];decades=[];accounts=[]
from collections import defaultdict
import subprocess,io
def prior(folder):
    path=H.parent/folder/"comparison.csv"
    raw=subprocess.check_output(["git","-C",str(H.parents[4]),"show","HEAD:"+str(path.relative_to(H.parents[4]))])
    return {x["run"]:x for x in csv.DictReader(io.StringIO(raw.decode()))}
old=prior(cfg["market"]["reference_folder"])
site=prior("site_growth_kt_20261228")
for spec in runs:
    d=root/spec["name"]
    if not (d/"market_checks.json").exists():
        if "--partial" in sys.argv:continue
        raise FileNotFoundError(d)
    a=load(d,"growth_checks.json")
    m=load(d,"market_checks.json")
    summary=load(d,"summary.json")
    w=load(d,"growth_yearly.csv")
    checks=load(d,"exact_control.json") if spec["market_reference"] else {}
    assert all(checks.values()) and a["body_money_nonzero"]==a["total_body_money_nonzero"]==a["missing_decisions"]==0
    assert m["demand_residuals"]==m["stock_residuals"]==m["price_differences"]==0
    if spec["shared_demand"]:assert a["nonzero_kernel_callbacks"]==0
    row=dict(run=d.name,identity=summary["identity"],mine_starts=a["mining_starts"],local_starts=a["local_starts"],expansions=a["expansions"],resumptions=a["resumptions"],
             blocked_site_years=a["blocked_site_years"],peak_rss_kib=a["peak_rss_kib"],kernel_nonzero_years=a["nonzero_kernel_callbacks"],kernel_residual=a["kernel_net"],controls_compared=len(checks),
             total_sold=show(sum((F(x["total_sold"]) for x in m["families"]),F())),unsold_2226=show(sum((F(x["final_stock"]) for x in m["families"]),F())),
             total_lost_for_funds=show(sum((F(x["total_lost_for_funds"]) for x in m["families"]),F())),
             peak_residents=max(w,key=lambda x:F(x["residents"]))["residents"],peak_year=max(w,key=lambda x:F(x["residents"]))["year"])
    for y in cfg["growth"]["report_years"]:
        v=next(x for x in w if int(x["year"])==y)
        for f in ("residents","bodies_with_anything","active","idle","capacity_units"):row[f+"_"+str(y)]=v[f]
    account=load(d,"earth_account_yearly.csv")
    row["earth_account_final"]=account[-1]["closing"]
    accounts.extend(dict(run=d.name,**x) for x in account)
    for baseline,prior_rows in [(n,old[n]) for n in ("M3","M5")]+[("A3",site["A3"])]:
        for y in cfg["growth"]["report_years"]:
            key="residents_"+str(y)
            row["delta_"+key+"_vs_"+baseline]=show(F(row[key])-F(prior_rows[key]))
    by=defaultdict(list)
    table=load(d,"input_identity.json")["family_price_table"]
    for v in load(d,"market_reconciled.csv"):
        by[v["family"],int(v["year"])//10*10].append(v)
    for (family,decade),vv in sorted(by.items()):
        ratios=[F(x["price"])/F(table[family]["unit_sale_price"]) for x in vv]
        decimals=[float(x) for x in ratios]
        decades.append(dict(run=d.name,family=family,decade=decade,first_year=vv[0]["year"],last_year=vv[-1]["year"],
            low_ratio_exact=show(min(ratios)),high_ratio_exact=show(max(ratios)),low_ratio_display=format(min(decimals),".8g"),high_ratio_display=format(max(decimals),".8g")))
    rows.append(row)
    market.extend(dict(run=d.name,**x) for x in m["families"])
    years.extend(dict(run=d.name,**x) for x in w)
    summaries.append(summary)
write(H/"comparison.csv",rows)
write(H/"price_ratios_by_decade.csv",decades)
write(H/"earth_account_totals.csv",accounts)
write(H/"family_comparison.csv",market)
write(H/"yearly_totals.csv",years)
(root/"results.json").write_text(json.dumps(summaries,indent=2,sort_keys=True)+"\n")
write(root/"yearly_totals.csv",[x for row in rows for x in load(root/row["run"],"yearly.csv")])
lines=["# Market fix: elastic Earth demand and shared-account audit","",
"EXPERIMENTAL NONCANON — every authored value is PLACEHOLDER.","",
"All 90 bodies, 20 sponsors and the full 201-year clock. Each run has market_reconciled.csv (family-year demand, inventory, price, sale and exact identities) and growth_yearly.csv (people, assets and memory). Model resource units cannot be converted to tonnes from these records.","",
"|Run|Mine starts|Capacity additions|2100 bodies / residents|2226 bodies / residents|Active in 2226|Total unsold in 2226|Nonzero global callback years|",
"|---|---:|---:|---:|---:|---:|---:|---:|"]
for r in rows:
    points=[str(r["bodies_with_anything_"+str(y)])+" / "+r["residents_"+str(y)] for y in cfg["growth"]["report_years"]]
    last=str(cfg["clock"]["end_year"])
    lines.append("|"+"|".join(str(r[x]) for x in ("run","mine_starts","expansions"))+"|"+"|".join(points)+"|"+str(r["active_"+last])+"|"+r["unsold_2226"]+"|"+str(r["kernel_nonzero_years"])+"|")
lines+=["","Market-off runs retain per-project endowments. The previous shared-demand M3–M5 already used one shared Earth market account and zero project endowments. The explicit account switch retains that actual funding path; N6 therefore isolates and verifies that no economic change occurs. The original annual inflow, posted on the existing callback schedule, is unchanged. No new buyer wealth. Exact account reconciliation uses opening balance + posted inflows − actual purchases = closing balance. See earth_account_yearly.csv for every case.","",
"Starting quantities are the peak simultaneous X0 sellers times each authored annual template quantity. The new growth rate and price sensitivity were chosen before running. The quantity path is starting quantity times (1 + growth) to the power of elapsed years. The base price compounds by (previous demand / previous offered supply) to the power k. If offered supply is zero it stays unchanged. Effective price also multiplies by the existing authored scenario index. New demand = that quantity path × (original authored price / current effective indexed price)^e, computed after the unchanged price rule. Demand and the market component of the price use the existing demographic precision count as significant digits with round half even. Exact accounting uses the resulting finite decimal quantities; there is no reconciliation tolerance.","",
"Every operational opportunity offers all inventory then available at that site. An inactive mine with stock remains in storage. No spoilage, no new sale windows, no buyer outside Earth. A finite buyer account can purchase only what it can afford. Partial affordable quantities are rounded down to the existing 18 decimal places. This is a quantity representation, not a residual tolerance. Whole offers are unchanged. Gross unpaid offers sum requested minus paid quantities when cash is insufficient; net lost demand is the part of still-unfilled demand that was offered but unpaid, counted only once. Thus demand = sold + remaining after funds + lost. Original physically remaining demand (including unpaid) is preserved for the owner view and price rule. Cash-based margin screening before extraction is not an offer and is not counted as a lost purchase. No sale means no distribution. The existing plant jobs convention uses actual sale or commissioning; it does not assign base jobs for unsold extraction alone.","",
"Prior market observation includes production, completed sales, unsold stock, price, realized price (blank if no sale), demand, supply offered and remaining demand. For prospective increment q, expected extra sales = min(q, max(0, prior demand - prior offered) × q / (prior offered + q)). Payback divides commitment by (expected sales × prior posted price − full incremental operating cost − applicable maintenance). The expected sales share cannot exceed increment q. No same-year market information is used for the owner test. The first studies and inherited selection order stay in place.","",
"Original arithmetic remains for disabled controls. Any nonzero callback diagnostic is a failure of strict whole-kernel conservation. Market-enabled callbacks reject any nonzero diagnostic; body-account and demand audits use exact fractions. See each growth_yearly.csv and exact_control.json. No amounts are changed to force equality.","",
"## Family outcomes","","|Run|Family|Initial price|Min price|Max price|Final price|Final demand|Final stock|","|---|---|---:|---:|---:|---:|---:|---:|"]
for row in market:lines.append("|"+"|".join(str(row[x]) for x in ("run","family","first_price","min_price","max_price","last_price","last_demand","final_stock"))+"|")
lines+=["","## Price sanity by decade","","Calendar decades (partial opening and closing decades). Exact ratios in price_ratios_by_decade.csv; displayed ratios rounded for readability only, never used in simulation.","","|Run|Family|Years|Min / original|Max / original|","|---|---|---|---:|---:|"]
for x in decades:lines.append("|"+"|".join(str(v) for v in (x["run"],x["family"],x["first_year"]+"–"+x["last_year"],x["low_ratio_display"],x["high_ratio_display"]))+"|")
lines+=["","## Authored settings","", "~~~json",json.dumps(cfg,indent=2),"~~~"]
(H/"REPORT.md").write_text("\n".join(lines)+"\n")
for x in rows:print(x)
