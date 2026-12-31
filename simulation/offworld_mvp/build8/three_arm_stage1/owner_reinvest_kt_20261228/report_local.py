"""Render the actual results and exact output manifest, no model changes."""
from pathlib import Path
from decimal import Decimal as D
import csv,hashlib,json,sys
H=Path(__file__).resolve().parent
R=H/"runs"
def read(p):return json.loads(p.read_text())
cfg=read(H/"local_demand_settings.json")
specs=cfg["step6"]["runs"]
rows=[]
for spec in specs:
    p=R/spec["name"]
    if not (p/"local_summary.json").exists():continue
    local=read(p/"local_summary.json")
    result=read(p/"summary.json")
    with (p/"local_yearly.csv").open() as f:yrs=list(csv.DictReader(f))
    y=local["final_year"];t=local["yearly_totals"]
    rows.append(dict(run=spec["name"],peak_year=local["peak_year"],peak_residents=local["peak_residents"],
        residents_final=local["residents_2226"],settlements_final=local["settlements_2226"],
        site_jobs_final=y["site_jobs"],local_jobs_final=y["local_jobs"],mining_projects=result["first_projects"]+result["further_projects"],
        local_projects=local["local_projects"],installed=local["installed_projects"],blocked_site_years=t["blocked_sites"],
        investment=t["local_investment"],site_wages=t["site_wages"],local_wages=t["local_wages"],
        household_spending=t["household_spending"],household_outflow=t["household_outflow"],capital_investment=t["capacity_investment"],
        founders=t["founders"],births=t["births"],deaths=t["deaths"],departures=t["departures"],residual=local["conservation_residual"],
        body_years=local["body_year_count"],need_years=local["need_year_count"],
        peak_rss_kib=local["peak_rss_kib"],runtime_seconds=result["runtime_seconds"]))
if rows:
    with (H/"run_comparison.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
settings_hash=hashlib.sha256((H/"local_demand_settings.json").read_bytes()).hexdigest()
lines=["# Local demand replay — measured output","",f"Settings SHA-256: `{settings_hash}`","",
       "All new inputs below are PLACEHOLDERS, not calibrated to canon. Existing world, mining prices and demographic inputs unchanged.","",
       "| Run | Peak year | Peak residents | Final residents | Final local jobs | Mining projects | New local projects | Final settlements |","|---|---:|---:|---:|---:|---:|---:|---:|"]
for x in rows:
    lines.append("| {run} | {peak_year} | {peak_residents:.3f} | {residents_final:.3f} | {local_jobs_final:.3f} | {mining_projects} | {local_projects} | {settlements_final} |".format(**{**x,**{k:D(x[k]) for k in ("peak_residents","residents_final","local_jobs_final")}}))
lines+=["","Each completed row contains exact per-body and annual settlement-account reconciliation; see local_body_year.csv and local_yearly.csv. Separate inherited whole-kernel residuals are not disguised as local zeroes.",
        "", "## Authored settings", "", "```json",json.dumps(cfg["local_demand"],indent=2),"```","", "## Run inputs and used family price tables"]
for spec in specs:
    lines+=["",f"### {spec['name']}","","```json",json.dumps(spec,indent=2),"```"]
    ident=R/spec["name"]/"input_identity.json"
    if ident.exists():
        inp=read(ident)
        lines += [f"Identity: `{inp['run_identity_sha256']}`",f"World: `{inp['world_id']}`","","```json",json.dumps(inp["family_price_table"],indent=2),"```"]
lines+=["","## Boundaries","",
        "Demand comes exclusively from the previous end-year stock. Actual paid delivery drives jobs, as opposed to nominal installed jobs. The inherited housing and founding rules are applied causally rather than relying on future last-sale data. Supplier retained earnings are not silently redistributed. Water is a processing/recycling placeholder, and no resource deposit is consumed. No household subsistence, migration, closure, or housing feedback is modeled. R0 has no local demand, transfers or projects.",
        "","Raw outputs, run comparisons, exact controls and settings are in this directory. Private checkpoints and any output above 25,000,000 bytes are not committed; see manifest. The original control was compared with the recorded hash only."]
(H/"REPORT.md").write_text("\n".join(lines)+"\n")
print(json.dumps(rows,indent=2))
