"""All body-years and needs, plus exactly reconciled annual totals."""
from collections import Counter,defaultdict
from decimal import Decimal as D
from pathlib import Path
from fractions import Fraction as F
import csv,json
from local_demand import LocalEconomy,dec,total

def write_csv(path,records):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]))
        w.writeheader();w.writerows(records)

def save(directory,e):
    body=e.rows;need=e.need_rows
    assert len(body)==len(e.bodies)*(e.end-e.first+1)
    assert len(need)==len(body)*len(e.needs)
    assert len({(r["body"],r["year"]) for r in body})==len(body)
    assert len({(r["body"],r["year"],r["need"]) for r in need})==len(need)
    assert all(F(r["money_residual"])==0 for r in body)
    write_csv(directory/"local_body_year.csv",body)
    write_csv(directory/"local_need_year.csv",need)
    (directory/"local_capacity_projects.json").write_text(json.dumps(e.projects,default=str,indent=2)+"\n")
    with (directory/"progress_yearly.csv").open() as f:memory={int(r["year"]):r for r in csv.DictReader(f)}
    bodies=defaultdict(list);needs=defaultdict(list)
    for r in body:bodies[r["year"]].append(r)
    for r in need:needs[r["year"],r["need"]].append(r)
    yearly=[]
    occ=D(e.demo["occupied_settlement_min_expected_residents"])
    for y in range(e.first,e.end+1):
        group=bodies[y]
        row=dict(year=y,demand_enabled=group[0]["demand_enabled"])
        for field in group[0]:
            if field not in ("year","body","demand_enabled"):
                row[field]=dec(total(x[field] for x in group))
        assert F(row["money_in"])-F(row["money_out"])-(F(row["money_closing"])-F(row["money_opening"]))==0
        row["settlements"]=sum(D(x["residents"])>=occ for x in group)
        row["projects_started"]=row["site_projects_started"]+row["local_projects_started"]
        for n in e.needs:
            for key in ("demand","capacity","under_construction","unmet","delivered","undelivered","local_jobs","spending","new_capacity","capacity_started","unmet_after_commitment"):
                row[n+"_"+key]=dec(total(x[key] for x in needs[y,n]))
        row.update(current_rss_kib=memory[y]["current_rss_kib"],peak_rss_kib=memory[y]["peak_rss_kib"])
        yearly.append(row)
    write_csv(directory/"local_yearly.csv",yearly)
    peak=max(yearly,key=lambda x:x["residents"])
    summary=dict(body_year_count=len(body),need_year_count=len(need),annual_count=len(yearly),peak_residents=peak["residents"],peak_year=peak["year"],
        residents_2226=yearly[-1]["residents"],settlements_2226=yearly[-1]["settlements"],local_jobs_2226=yearly[-1]["local_jobs"],
        local_projects=len(e.projects),installed_projects=sum(x["status"]=="INSTALLED" for x in e.projects),
        conservation_residual="0",nonzero_body_year_residuals=0,nonzero_annual_residuals=0,
        yearly_totals={key:dec(total(x[key] for x in yearly)) for key in ("founders","births","deaths","departures","site_wages","local_wages","household_income","household_spending","household_outflow","local_investment","capacity_investment","construction_outflow","local_projects_started","site_projects_started","blocked_sites","local_projects_blocked")},
        final_year=yearly[-1],peak_rss_kib=max(int(r["peak_rss_kib"]) for r in yearly))
    (directory/"local_summary.json").write_text(json.dumps(summary,default=str,indent=2)+"\n")
    return summary,{r["year"]:dict(base_jobs=r["site_jobs"],residents=r["residents"],settlements=r["settlements"],required_import_tonnes=r["required_import_tonnes"]) for r in yearly}

def live(directory,e):return save(directory,e)

def off(directory,campaign,inv,config,spec,demography,clock):
    e=LocalEconomy(inv["body_catalog"],clock,config,spec,demography)
    for y in range(e.first,e.end+1):e.empty_year(y)
    with (directory/"settlement/body_year.csv").open() as f:
        old={(r["body"],int(r["year"])):r for r in csv.DictReader(f)}
    starts=Counter((r["body"],r["year"]) for r in campaign.started)
    blocked=Counter((r["body"],r["year"]) for r in campaign.cash_blocks)
    mapping=dict(residents="resident_headcount",site_jobs="base_jobs",inherited_service_jobs="service_jobs",housing_capacity="housing_capacity",founders="founders_from_earth",births="births",deaths="deaths",departures="departures_to_earth",required_import_tonnes="required_import_tonnes")
    for row in e.rows:
        key=row["body"],row["year"];r=old[key]
        for dest,src in mapping.items():row[dest]=D(r[src])
        row.update(demand_enabled=False,site_projects_started=starts[key],blocked_sites=blocked[key])
    for row in e.need_rows:row["demand_enabled"]=False
    return save(directory,e)
