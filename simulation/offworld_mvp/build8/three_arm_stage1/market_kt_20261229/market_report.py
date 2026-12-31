from audit_growth import H,cfg,load,write,F,show
import json,sys,csv
runs=cfg["step6"]["runs"]
root=H/"runs"
rows=[];market=[];years=[];summaries=[]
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
             peak_residents=max(w,key=lambda x:F(x["residents"]))["residents"],peak_year=max(w,key=lambda x:F(x["residents"]))["year"])
    for y in cfg["growth"]["report_years"]:
        v=next(x for x in w if int(x["year"])==y)
        for f in ("residents","bodies_with_anything","active","idle","capacity_units"):row[f+"_"+str(y)]=v[f]
    rows.append(row)
    market.extend(dict(run=d.name,**x) for x in m["families"])
    years.extend(dict(run=d.name,**x) for x in w)
    summaries.append(summary)
write(H/"comparison.csv",rows)
write(H/"family_comparison.csv",market)
write(H/"yearly_totals.csv",years)
(root/"results.json").write_text(json.dumps(summaries,indent=2,sort_keys=True)+"\n")
write(root/"yearly_totals.csv",[x for row in rows for x in load(root/row["run"],"yearly.csv")])
lines=["# Simple Earth market","",
"EXPERIMENTAL NONCANON — every authored value is PLACEHOLDER.","",
"All 90 bodies, 20 sponsors and the full 201-year clock. Each run has market_reconciled.csv (family-year demand, inventory, price, sale and exact identities) and growth_yearly.csv (people, assets and memory). Model resource units cannot be converted to tonnes from these records.","",
"|Run|Mine starts|Capacity additions|2100 bodies / residents|2226 bodies / residents|Active in 2226|Total unsold in 2226|Nonzero global callback years|",
"|---|---:|---:|---:|---:|---:|---:|---:|"]
for r in rows:
    points=[str(r["bodies_with_anything_"+str(y)])+" / "+r["residents_"+str(y)] for y in cfg["growth"]["report_years"]]
    last=str(cfg["clock"]["end_year"])
    lines.append("|"+"|".join(str(r[x]) for x in ("run","mine_starts","expansions"))+"|"+"|".join(points)+"|"+str(r["active_"+last])+"|"+r["unsold_2226"]+"|"+str(r["kernel_nonzero_years"])+"|")
lines+=["","The old runs use the original private endowments and per-project allowances. Shared demand uses the same Earth market annual money inflow, with a single buyer drawing from its actual funds. Legacy per-project buyer accounts are started empty and no longer fund purchases. No buyer wealth is created.","",
"Starting quantities are the peak simultaneous X0 sellers times each authored annual template quantity. The new growth rate and price sensitivity were chosen before running. The quantity path is starting quantity times (1 + growth) to the power of elapsed years. The base price compounds by (previous demand / previous offered supply) to the power k. If offered supply is zero it stays unchanged. Effective price also multiplies by the existing authored scenario index. Demand and the market component of the price use the existing demographic precision count as significant digits with round half even. Exact accounting uses the resulting finite decimal quantities; there is no reconciliation tolerance.","",
"Every operational opportunity offers all inventory then available at that site. An inactive mine with stock remains in storage. No spoilage, no new sale windows, no buyer outside Earth. A finite buyer account can purchase only what it can afford. Partial affordable quantities are rounded down to the existing 18 decimal places. This is a quantity representation, not a residual tolerance. Whole offers are unchanged. No sale means no distribution. The existing plant jobs convention uses actual sale or commissioning; it does not assign base jobs for unsold extraction alone.","",
"Prior market observation includes production, completed sales, unsold stock, price, realized price (blank if no sale), demand, supply offered and remaining demand. For prospective increment q, expected extra sales = min(q, max(0, prior demand - prior offered) × q / (prior offered + q)). Payback divides commitment by (expected sales × prior posted price − full incremental operating cost − applicable maintenance). The expected sales share cannot exceed increment q. No same-year market information is used for the owner test. The first studies and inherited selection order stay in place.","",
"Original arithmetic remains for disabled controls. Any nonzero callback diagnostic is a failure of strict whole-kernel conservation. Market-enabled callbacks reject any nonzero diagnostic; body-account and demand audits use exact fractions. See each growth_yearly.csv and exact_control.json. No amounts are changed to force equality.","",
"## Family outcomes","","|Run|Family|Initial price|Min price|Max price|Final price|Final demand|Final stock|","|---|---|---:|---:|---:|---:|---:|---:|"]
for row in market:lines.append("|"+"|".join(str(row[x]) for x in ("run","family","first_price","min_price","max_price","last_price","last_demand","final_stock"))+"|")
lines+=["","## Authored settings","", "~~~json",json.dumps(cfg,indent=2),"~~~"]
(H/"REPORT.md").write_text("\n".join(lines)+"\n")
for x in rows:print(x)
