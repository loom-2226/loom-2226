"""Make the compact comparison from reconciled yearly records."""
from audit_growth import H,cfg,G,load,write,show,F
import json, csv, hashlib, sys
cases=cfg["step6"]["runs"]
rows=[]
ref=H/"runs"/cases[0]["name"]
source=load(ref,next(ref.glob("*_report.json*")).name.removesuffix(".gz"))["scenario"]["project"]
for case in cases:
    d=H/"runs"/case["name"]
    if not (d/"growth_checks.json").exists():
        if "--partial" in sys.argv:continue
        raise FileNotFoundError(case["name"])
    checks=load(d,"growth_checks.json")
    summary=load(d,"summary.json")
    annual=load(d,"growth_yearly.csv")
    if case["control_compare"]:
        diffs=load(d,"control_comparison.json")
        assert not any(v for k,v in diffs.items() if k!="authored_input_metadata")
    r={k:v for k,v in checks.items() if k!="report_years"}
    for item in checks["report_years"]:
        for k in ("residents","bodies_with_anything","active","idle","operating","capacity_units","known","tranches","extracted","discovered"):
            r[k+"_"+str(item["year"])]=item[k]
    r["mission_share"]=case["second_project_cost_share"]
    r["owner_spent"]=summary["owner_reinvestment_spent"]
    r["stranded"]=summary["stranded_balance"]
    r["peak_year"]=max(annual,key=lambda v:F(v["residents"]))["year"]
    r["peak_residents"]=max(annual,key=lambda v:F(v["residents"]))["residents"]
    r.update(summary["rejections"])
    if case["A"] or case["C"]:
        a=load(d,"annual.json")[-1]
        r.update({k+"_idle_end":a.get(k,0) for k in ("MARGIN","DEPOSIT","SCHEDULE")})
    else:
        r.update({k+"_idle_end":"" for k in ("MARGIN","DEPOSIT","SCHEDULE")})
    rows.append(r)
for r in rows:
    for y in G["report_years"]:
        k="residents_"+str(y)
        r["delta_"+k]=show(F(r[k])-F(rows[0][k]))
write(H/"comparison.csv",rows)
if "--partial" not in sys.argv:
    root=H/"runs"
    summaries=[load(root/case["name"],"summary.json") for case in cases]
    (root/"results.json").write_text(json.dumps(summaries,indent=2,sort_keys=True)+"\n")
    write(root/"yearly_totals.csv",[x for case in cases for x in load(root/case["name"],"yearly.csv")])
report=["# Site life, cost and growth","",cfg["growth"]["classification"],"",
        "The table counts commissioned bodies including idle sites. Residents are expected people. Each annual CSV carries the exact values.","",
        "|Run|Mine starts|Capacity additions|"+ "|".join("Bodies / residents "+str(y) for y in G["report_years"])+"|Kernel years with nonzero residual|",
        "|---|---:|---:|"+"---:|"*len(G["report_years"])+"---:|"]
for r in rows:
    report.append("|"+r["run"]+"|"+str(r["mining_starts"])+"|"+str(r["expansions"])+"|"+"|".join(str(r["bodies_with_anything_"+str(y)])+" / "+r["residents_"+str(y)] for y in G["report_years"])+"|"+str(r["nonzero_kernel_callbacks"])+"|")
report+=["","## Interpretation","","The inherited owner test values a unit of added production at the family price less unit operating cost. It ignores buyer saturation. Existing buyer demand and cash do not grow with capacity. Additional extraction can remain in inventory. An eligible mine may be cash-blocked. The operating column counts commissioning and actual sales under the inherited convention. The active column for annual life is eligibility after the margin and deposit tests.","",
         f"Construction costs {source['physical_construction_cost']} and the operating float is {source['operating_float']} in these runs. A further project pays both plus the mission quote times the listed share. Additions only pay pro-rata construction. Funding and cash records remain attached to the same owner and body.","",
         "The exact sum of all body accounts is checked independently of the inherited whole-kernel callback diagnostic. Any nonzero callback is a failed strict whole-kernel check. No rounding threshold is used to count it. See growth_yearly.csv and comparison.csv.","",
         "For every run see deposit_identity.csv.gz for individual deposit equations and growth_yearly.csv for annual totals. Mine starts include uncommissioned projects. The operating column also includes commissioning without a sale. The state is reported separately. Deposits include the accessible quantities from completed studies only.","",
         "More mined bodies did not drive the largest population change. The discovery setting replenishes each working deposit by half a template extraction per successful operating year. Annual life alone changed little. Cheaper missions brought more starts and an earlier population peak. At a quarter of the mission quote the final footprint also lost one body.","",
         "For both growth cases, owners bought additions while new mines failed the owner affordability or payback tests. No further mine started. This is a joint test of capacity growth and the inherited payback screen. The price, maintenance and tranche trial also changes several inputs together. These comparisons do not isolate individual effects within either combination. See mechanisms.csv for unsold stocks and the exact footprint differences.","",
         "The combined case ended with every commissioned mine idle. Deposit means the specific mine could no longer draw its full annual requirement from its own family and body. Other deposits cannot substitute. The remaining mines failed the annual margin test. The eligible count in the fixed-schedule growth case includes cash-blocked sites. See the operating and blocked columns before reading active as sales.","",
         "The baseline and mission-only cases retain the original arithmetic. Dynamic cases use the inherited higher working precision. The strict annual audit is separate from the legacy internal threshold in run_sweep.py. Exact body-account balances do not remove nonzero global residuals.","",
         "## Controls","",
         "X0 matches the ordered O1 evidence in exact.json. The full economic report comparison is in raw_equivalence.json. The two disabled runs have their own control_comparison.json against Step 4. The event and transaction comparison is in runs/equivalence.json. The original control is a recorded hash comparison only.","",
         "|Case|Nonzero body balances after accounting for transfers|Nonzero deposit identities|Missing decisions|Whole-kernel callback residual sum|",
         "|---|---:|---:|---:|---:|",
         *["|"+x["run"]+"|"+"|".join(str(x[k]) for k in ("body_money_nonzero","deposit_nonzero","missing_decisions","kernel_net"))+"|" for x in rows],"",
         "## Authored settings and reasons","","The complete settings below apply to the run identities. The price table in each input identity is the starting table. Annual effective prices for the dynamic cases are in price_rows.json, with the opening clock cell at the default index.","","~~~json",json.dumps(cfg,indent=2),"~~~"]
(H/"REPORT.md").write_text("\n".join(report)+"\n")
for r in rows:
    print(r["run"],r["mining_starts"],r["expansions"],r["resumptions"],r["blocked_site_years"],r["nonzero_kernel_callbacks"],r["kernel_net"],*[str(r["bodies_with_anything_"+str(y)])+"/"+r["residents_"+str(y)] for y in G["report_years"]],r["peak_rss_kib"])
