"""Read the version 0 files only. No simulation, database, or prose generation."""
import argparse,json
from decimal import Decimal as D
from pathlib import Path
from world_schema import SNAP,PROJECT,RECORD,LIMITS,validate,TARGETS

H=Path(__file__).resolve().parent
def read(p,schema):
    obj=json.loads(p.read_bytes());validate(obj,schema);return obj
def cell(body,year):
    if not body or not all(c.isalnum() or c=="_" for c in body):raise ValueError("Use a catalog body key")
    p=H/"world"/body.upper()/(str(year)+".json")
    if not p.exists():p=H/"samples"/body.upper()/(str(year)+".json")
    if not p.exists():raise ValueError("Body-year not available; generate full export or use a committed sample")
    return read(p,SNAP)
def index():
    projects={p["project_id"]:p for p in read(H/"shared/projects.json",[PROJECT])}
    records={r["record_id"]:r for r in read(H/"shared/records.json",[RECORD])}
    limits={l["id"]:l for l in read(H/"limitations.json",LIMITS)}
    return projects,records,limits
def line(p):
    return f'{p["project_id"]} | owner {p["owner"]} | decision {p["decision_reference"]} | funding {p["funding_source"]}' + (f' | funding decision {p["funding_decision_reference"]}' if p["funding_decision_reference"] else "")
def brief(body,year):
    x=cell(body,year);projects,records,limits=index()
    p=x["population"];out=[f'{x["body"]} {x["year"]} — {x["classification"]}',f'Run {x["run_identity_sha256"]}',
       f'Residents: {p["residents"]} ({p["settlement_label"]}); site jobs: {p["site_jobs"]}; inherited service jobs: {p["inherited_service_jobs"]}; paid local jobs: {p["local_jobs"]}.',
       f'Housing capacity proxy: {p["housing_capacity"]}; required imports (not delivered): {p["required_import_tonnes"]}.',
       f'Founders: {p["founders"]}; births: {p["births"]}; deaths: {p["deaths"]}; departures: {p["departures"]}. {p["basis"]}']
    for t in TARGETS:
        v=x["targets"][t];out.append(f'{t}: {v["status"]} ({len(v["records"])} references)')
        for rid in v["records"]:
            r=records[rid];a=projects[r["project_id"]];details=[]
            for k in ("capacity","size_class","family","need","quantity","quantity_unit","sale_transaction_ref","destination_market","shipment_count","trigger_sale_transaction"):
                if r[k] is not None:details.append(f'{k}={r[k]}')
            if t=="SURFACE_INFRASTRUCTURE":details.append("commissioning/sale activity this year" if a["project_id"] in x["operating_projects"] else "no commissioning/sale this year")
            if t=="POPULATIONS":details=["contributing project; no separate demographic decision"]
            out.append(f'  {r["kind"]}: {line(a)} | '+", ".join(details))
            if r["contributing_projects"]:out.append("  Node contributor projects: "+"; ".join(line(projects[k]) for k in r["contributing_projects"]))
    if x["pending_local_projects"]:
        out.append("Local capacity under construction: "+"; ".join(line(projects[k]) for k in x["pending_local_projects"]))
    for n in x["needs"]:
        out.append(f'  {n["need"]}: demand {n["demand"]}; installed capacity {n["capacity"]}; pending before new starts {n["under_construction"]}; unmet {n["unmet"]}; paid jobs {n["local_jobs"]}')
    for n in x["needs"]:
        if n["capacity_projects"] or n["pending_projects"] or n["new_projects"]:
            out.append("  "+n["need"]+" capacity decision links: "+"; ".join(line(projects[k]) for k in dict.fromkeys(n["capacity_projects"]+n["pending_projects"]+n["new_projects"])))
    out.append("Subtargets: "+", ".join(k+"="+v for k,v in x["subtarget_statuses"].items()))
    c=x["canon_comparison"];out.append(f'Canon {c["year"]}: {c["population"] if c["population"] is not None else c["status"]} — {c["label"]}')
    out.append("Applicable limits:")
    out.extend(f'  {k}: {limits[k]["wording"]} [{limits[k]["source"]}]' for k in x["limit_ids"])
    return "\n".join(out)
def compare(body,y1,y2):
    a,b=cell(body,y1),cell(body,y2);p,r,_=index();out=[f'{a["body"]}: {y1} to {y2} — {a["classification"]}']
    for k in ("residents","settlement_label","site_jobs","inherited_service_jobs","local_jobs","housing_capacity","required_import_tonnes"):
        out.append(f'{k}: {a["population"][k]} -> {b["population"][k]}')
    for t in TARGETS:
        v,w=a["targets"][t],b["targets"][t];old,new=set(v["records"]),set(w["records"])
        out.append(f'{t}: {v["status"]} -> {w["status"]}; {len(new-old)} added, {len(old-new)} no longer listed')
        for mark,ids in (("+",new-old),("-",old-new)):
            for rid in sorted(ids):out.append(f'  {mark} {r[rid]["kind"]} | {line(p[r[rid]["project_id"]])}')
    for v,w in zip(a["needs"],b["needs"]):
        assert v["need"]==w["need"]
        out.append(f'{v["need"]}: demand {v["demand"]} -> {w["demand"]}; capacity {v["capacity"]} -> {w["capacity"]}; unmet {v["unmet"]} -> {w["unmet"]}')
    return "\n".join(out)
def year_page(y):
    paths=sorted((H/"world").glob("*/"+str(y)+".json"))
    if not paths:raise ValueError("Full export is required for year; samples are not coverage")
    values=[read(p,SNAP) for p in paths]
    values=[x for x in values if any(t["status"]=="PRESENT" for t in x["targets"].values()) or x["pending_local_projects"]]
    values.sort(key=lambda x:(-D(x["population"]["residents"]),x["body"]))
    return "\n".join([f'{y} — {len(values)} bodies with recorded activity/assets; EXPERIMENTAL NONCANON VERSION 0']+
       [f'{x["body"]}: {x["population"]["residents"]} residents ({x["population"]["settlement_label"]}); '+", ".join(t+"="+str(len(v["records"])) for t,v in x["targets"].items() if v["status"]=="PRESENT") for x in values])
if __name__=="__main__":
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("brief");a.add_argument("body");a.add_argument("year",type=int)
    a=sub.add_parser("compare");a.add_argument("body");a.add_argument("year1",type=int);a.add_argument("year2",type=int)
    a=sub.add_parser("year");a.add_argument("year",type=int)
    a=ap.parse_args()
    print(brief(a.body,a.year) if a.mode=="brief" else compare(a.body,a.year1,a.year2) if a.mode=="compare" else year_page(a.year))
