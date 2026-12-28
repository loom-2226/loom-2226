"""Check exported annual lag, physical balance and local settlement cash exactly."""
import csv,json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
H=Path(__file__).resolve().parent
cfg=json.loads((H/"local_demand_settings.json").read_text())
needs={x["need"]:x for x in cfg["local_demand"]["needs"]}
clock=cfg["clock"]
def rows(p):
    with p.open() as f:return list(csv.DictReader(f))
checks={}
for spec in cfg["step6"]["runs"]:
    p=H/"runs"/spec["name"]
    if not (p/"local_summary.json").exists():continue
    br=rows(p/"local_body_year.csv");nr=rows(p/"local_need_year.csv")
    bg={(r["body"],int(r["year"])):r for r in br}
    assert len(bg)==len(br)
    assert len(nr)==len(br)*len(needs)
    assert len({(r["body"],r["year"],r["need"]) for r in nr})==len(nr)
    for r in br:
        assert F(r["money_in"])-F(r["money_out"])-F(r["money_closing"])+F(r["money_opening"])==F(r["money_residual"])==0
    for r in nr:
        y=int(r["year"]);n=needs[r["need"]]
        pop=F(bg[r["body"],y-1]["residents"]) if y>clock["start_year"] else F(0)
        assert F(r["demand"])==(pop*F(n["annual_units_per_resident"]) if spec["demand_enabled"] else F(0))
        assert F(r["demand"])-F(r["capacity"])-F(r["under_construction"])==F(r["unmet"])
        assert F(r["delivered"])<=F(r["demand"]) and F(r["delivered"])<=F(r["capacity"])
        assert F(r["delivered"])*F(n["jobs_per_used_capacity"])==F(r["local_jobs"])
    projects=json.loads((p/"local_capacity_projects.json").read_text())
    assert all(x["decision_reference"] and x["funding_transaction"] for x in projects)
    assert all(x["completion_year"]-x["start_year"]==needs[x["need"]]["build_years"] for x in projects)
    assert all(x["installed_year"]==x["completion_year"] and x["install_transaction"] for x in projects if x["status"]=="INSTALLED")
    assert len({x["project_id"] for x in projects})==len(projects)
    checks[spec["name"]]=dict(body_years=len(br),need_years=len(nr),cash_residual="0",lag_mismatches=0,capacity_gap_mismatches=0,projects=len(projects),missing_decision_or_funding=0)
(H/"exact_demand_checks.json").write_text(json.dumps(checks,indent=2)+"\n")
print(json.dumps(checks,indent=2))
