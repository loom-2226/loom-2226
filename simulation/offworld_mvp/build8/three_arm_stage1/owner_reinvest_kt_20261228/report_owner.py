"""Compact descriptive table from completed public outputs."""
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
import json,csv
H=Path(__file__).resolve().parent
cfg=json.loads((H/"local_demand_settings.json").read_text())
rows=[]
for spec in cfg["step6"]["runs"]:
    p=H/"runs"/spec["name"]
    if not (p/"summary.json").exists():continue
    s=json.loads((p/"summary.json").read_text())
    with (p/"yearly.csv").open() as f:yearly=list(csv.DictReader(f))
    peak=max(yearly,key=lambda r:D(r["residents"]))
    ending=yearly[-1]
    decline=(D(peak["residents"])-D(ending["residents"]))/D(peak["residents"])*100 if D(peak["residents"]) else D(0)
    rows.append(dict(run=spec["name"],enabled=spec["owner_reinvestment_enabled"],share=spec["owner_reinvestment_share"],payback=spec["max_payback_years"],
        mines=s["first_projects"]+s["further_projects"],owner_projects=s["owner_projects"],last_start=s["last_start_year"],deposits_exhausted=s["exhausted_deposits"],sites_2226=s["sites_operating_2226"],crew_2226=s["crew_2226"],
        peak_residents=peak["residents"],peak_year=peak["year"],residents_2226=ending["residents"],decline_pct=str(decline),settlements_2226=s["settlements_2226"],
        new_spend=s["owner_reinvestment_spent"],old_scheduled_spend=s["scheduled_reinvestment_spent"],reinvest_received=s["reinvestment_received"],stranded=s["stranded_balance"],
        blocked_sites=len(s["cash_blocked_sites"]),cap_only=s["blocked_only_by_sponsor_limit"],peak_rss_kib=s["peak_rss_kib"],runtime_seconds=s["runtime_seconds"],**s["rejections"]))
with (H/"run_comparison.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps(rows,indent=2))
