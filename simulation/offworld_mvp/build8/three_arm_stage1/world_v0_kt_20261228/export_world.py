"""Build body-year cards from the exactly verified O1 replay; no kernel imports."""
import csv, hashlib, json, subprocess, shutil
from collections import Counter, defaultdict
from decimal import Decimal as D
from pathlib import Path
from world_schema import TARGETS, STATUSES, PROJECT, RECORD, SNAP, LIMITS, IDENTITY, SETTINGS, NEED, validate

H=Path(__file__).resolve().parent
ROOT=H.parents[4]
def load(p):return json.loads(p.read_bytes())
def rows(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def raw(o):return (json.dumps(o,sort_keys=True,separators=(",",":"),ensure_ascii=True)+"\n").encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def save(p,o,schema=None):
    if schema is not None:validate(o,schema)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw(o))
def select(schema, values):return {k:values.get(k,[] if isinstance(v,list) else None) for k,v in schema.items()}
cfg=load(H/"world_settings.json");validate(cfg,SETTINGS)
OLD=H.parent/cfg["source_folder"]; RUN=H/"runs"/cfg["source_run"]
assert not load(H/"exact_O1.json")["differences"]
o0=load(H/"exact_O0.json");assert not any(o0[k] for k in ("different_raw_files","report_differences","annual_differences","local_annual_differences"))
eq=load(H/"runs/equivalence.json")
assert eq["ordered_zero_tolerance"] and eq["transaction_counts"]==[8798,8798] and eq["event_count"]==290
limits=load(H/"limitations.json");validate(limits,LIMITS)
limit_ids=[x["id"] for x in limits];assert len(limit_ids)==len(set(limit_ids))
def applicable(t):return [x["id"] for x in limits if t in x["targets"] or "ALL" in x["targets"]]
identity0=load(RUN/"input_identity.json")
identity=dict(classification=cfg["classification"],source_commit=cfg["source_commit"],source_run=cfg["source_run"],world_id=identity0["world_id"],
 run_identity_sha256=identity0["run_identity_sha256"],run_settings_sha256=identity0["settings_sha256"],
 world_settings_sha256=digest(H/"world_settings.json"),limitations_sha256=digest(H/"limitations.json"),
 generator_sha256=digest(Path(__file__)),schema_sha256=digest(H/"world_schema.py"))
identity["world_identity_sha256"]=sha(raw(identity));save(H/"world_identity.json",identity,IDENTITY)
print("WORLD_IDENTITY",json.dumps(identity),flush=True);print("WORLD_SETTINGS",json.dumps(cfg),flush=True)
inv=load(RUN/"inventory.json"); catalog=inv["body_catalog"]; sponsors=inv["sponsor_catalog"]; lo,hi=inv["year_range"]; years=range(lo,hi+1)
assets={x["project_id"]:x for x in inv["assets"]}; decisions=inv["start_decisions"]
exp={x["project_id"]:x for x in load(RUN/"expansion_decisions.json")}
owner_decisions={x["candidate"]:x for x in load(RUN/"owner_decisions.json") if x["result"]=="FUNDED"}
fund=defaultdict(list)
for a in load(RUN/"owner_funding.json"):fund[a["project_id"]].append(a)
report=load(next(RUN.glob("*_report.json")))
finance={x["project_id"]:next(y for y in x["physical"] if y["stage"]=="FINANCE") for x in report["non_ceres_chain"]}
del report
projects={};records={};surface={};localrecord={};missing=[]
def add_project(p):
    validate(p,PROJECT);assert p["project_id"] not in projects
    projects[p["project_id"]]=p
    if not all(p[k] for k in ("project_id","decision_reference","owner","funding_source","funding_transactions")):missing.append(("project",p["project_id"]))
def add_record(r):
    validate(r,RECORD);assert r["record_id"] not in records
    p=projects[r["project_id"]]
    assert all(r[k]==p[k] for k in ("body","decision_reference","owner","funding_source","funding_decision_reference"))
    records[r["record_id"]]=r
    if not all(r[k] for k in ("project_id","decision_reference","owner","funding_source")):missing.append(("record",r["record_id"]))
for pid,a in assets.items():
    d=decisions[a["decision_reference"]];assert d["project_id"]==pid
    e=exp.get(pid);f=finance[pid];receipt_ids=[];source_projects=[];funding_transactions=[f["investment_tx"],f["disbursement_tx"]]
    if pid in owner_decisions:
        choice=owner_decisions[pid];assert e and e["decision_reference"]==choice["decision_reference"] and fund[pid]
        funding_source="OWNER_REINVESTMENT";funding_decision=choice["decision_reference"]
        for x in fund[pid]:
            assert x["decision_reference"]==funding_decision and x["owner"]==a["owner"] and x["body"]==a["body"]
            funding_transactions.append(x["transaction"]);source_projects.append(x["source_project"])
            receipt_ids.extend(z["receipt"] for z in x["receipts"])
    elif e:
        funding_source="RETURN_FUNDED";funding_decision=e["decision_reference"];funding_transactions.append(e["funding_transaction"])
        for x in e["funding_receipts"]:
            source_projects.append(x["project_id"]);receipt_ids.extend(x[k] for k in ("earmark_tx","refill_tx","return_tx","sale_tx") if x.get(k))
    else:
        funding_source="INITIAL_SPONSOR_FINANCIER";funding_decision=None
        receipt_ids.append(a["family_study_receipt"])
    add_project(select(PROJECT,dict(project_id=pid,body=a["body"],kind="MINING",owner=a["owner"],owner_type=a["owner_type"],sponsor=a["sponsor"],
        start_year=d["year"],commissioning_year=a["year_commissioned"],decision_reference=a["decision_reference"],funding_source=funding_source,
        funding_decision_reference=funding_decision,parent_project=e["parent_project"] if e else None,study_receipt=a["family_study_receipt"],
        study_observation=a["family_study_observation"],asset_id=a["asset_id"],funding_transactions=list(dict.fromkeys(funding_transactions)),
        funding_receipts=list(dict.fromkeys(receipt_ids)),funding_source_projects=list(dict.fromkeys(source_projects)))))
local=load(RUN/"local_capacity_projects.json")
for a in local:
    add_project(select(PROJECT,dict(project_id=a["project_id"],body=a["body"],kind="LOCAL_CAPACITY",owner=a["owner"],owner_type="SETTLEMENT",
        start_year=a["start_year"],commissioning_year=a["installed_year"],decision_reference=a["decision_reference"],funding_source="SETTLEMENT_INVESTMENT",
        funding_decision_reference=a["decision_reference"],asset_id=a["asset_id"],install_event=a["install_event"],funding_transactions=[a["funding_transaction"]])))
    if a["installed_year"] is not None:
        p=projects[a["project_id"]];rid=a["asset_id"];localrecord[p["project_id"]]=rid
        add_record(select(RECORD,dict(p,record_id=rid,target="LOCAL_CAPACITY",kind="INSTALLED_CAPACITY",start_year=a["installed_year"],capacity=a["capacity"],need=a["need"],limit_ids=applicable("LOCAL_CAPACITY"))))
old_targets=load(RUN/"targets.json")["records"]
for a in old_targets:
    t=a["target"]
    if t=="POPULATIONS":continue # replaced by actual year-end stock, jobs and lineage below
    p=projects[a["project_id"]]
    r=select(RECORD,dict(a,family=a["family_pursued"],funding_source=p["funding_source"],funding_decision_reference=p["funding_decision_reference"],limit_ids=applicable(t)))
    add_record(r)
    if t=="SURFACE_INFRASTRUCTURE":surface[p["project_id"]]=r["record_id"]
assert set(surface)==set(assets)
for p in projects.values():
    for pid in p["funding_source_projects"]:assert pid in projects
    if p["parent_project"]:assert p["parent_project"] in projects
for r in records.values():
    assert all(pid in projects for pid in r["contributing_projects"])
    assert all(d in decisions for d in r["contributing_decisions"])
save(H/"shared/projects.json",list(projects.values()),[PROJECT])
save(H/"shared/records.json",list(records.values()),[RECORD])

# Index only visible event years. Persistent records have no modeled retirement.
bybody=defaultdict(list);flow=defaultdict(list)
for r in records.values():
    if r["target"]=="FLOWS":flow[r["body"],r["start_year"]].append(r)
    else:bybody[r["body"]].append(r)
pop={(a["body"],int(a["year"])):a for a in rows(RUN/"local_body_year.csv")}
needs=defaultdict(list)
for a in rows(RUN/"local_need_year.csv"):
    needs[a["body"],int(a["year"])].append(select(NEED,a))
oldstatus={(a["body"],int(a["year"])):a for a in rows(RUN/"body_year_status.csv")}
lifecycle=load(RUN/"site_lifecycle.json");working=defaultdict(list)
for a in lifecycle:
    for y in set(a["sale_years"])|{a["commission_year"]}:working[a["body"],y].append(a["project_id"])
# Canon columns only, sourced from the previously committed comparison.
canon_bytes=subprocess.check_output(["git","-C",str(ROOT),"show",cfg["source_commit"]+":"+OLD.relative_to(ROOT).as_posix()+"/"+cfg["canon_reference"]])
import io
canon={a["body"]:a for a in csv.DictReader(io.StringIO(canon_bytes.decode()))}
assert set(canon)==set(catalog)
demo=load(H/"settings.json");staff=D(demo["inherited"]["staff_per_capacity"]);streak=int(demo["inherited"]["resident_consecutive_years"])
display_min=D(cfg["settlement_min_expected_residents"]);old_min=D(cfg["original_occupied_min_expected_residents"])
assert old_min==D(demo["occupied_settlement_min_expected_residents"])
assert len(pop)==len(oldstatus)==len(catalog)*len(years)
status_count=defaultdict(Counter);provenance=Counter();size=defaultdict(Counter);founding={};file_rows=[];coverage=defaultdict(Counter)
samples={(b,y) for b in cfg["brief_bodies"] for y in cfg["sample_years"]}
full=H/"world";assert not full.exists() # do not overwrite a prior export
for b in catalog:
    for y in years:
        a=pop[b,y]; current=[r for r in bybody[b] if r["start_year"]<=y and (r["end_year"] is None or y<=r["end_year"])]+flow[b,y]
        grouped=defaultdict(list)
        for r in current:grouped[r["target"]].append(r["record_id"])
        commissioned=[records[r]["project_id"] for r in grouped["SURFACE_INFRASTRUCTURE"]]
        active=working[b,y]
        assert sum((D(records[surface[p]]["capacity"])*staff for p in active),D(0))==D(a["site_jobs"])
        if D(a["founders"])>0:
            assert b not in founding
            founding[b]=(y,sorted({p for k in range(y-streak+1,y+1) for p in working[b,k]}))
        fy,fps=founding.get(b,(None,[]))
        local_installed=[records[r]["project_id"] for r in grouped["LOCAL_CAPACITY"]]
        needy={n["need"] for n in needs[b,y] if D(n["local_jobs"])>0}
        localjobs=[p for p in local_installed if records[localrecord[p]]["need"] in needy]
        pending=[p["project_id"] for p in local if p["body"]==b and p["start_year"]<=y and (p["installed_year"] is None or p["installed_year"]>y)]
        local_plans={p["project_id"]:p for p in local if p["body"]==b}
        for n in needs[b,y]:
            n["capacity_projects"]=[p for p in local_installed if local_plans[p]["need"]==n["need"]]
            n["pending_projects"]=[p for p in pending if local_plans[p]["need"]==n["need"] and local_plans[p]["start_year"]<y]
            n["new_projects"]=[p for p,a0 in local_plans.items() if a0["need"]==n["need"] and a0["start_year"]==y]
            n["prior_population_year"]=y-1 if y>lo else None
            n["basis"]="Demand from prior-year residents; capacity and paid jobs aggregate over linked installations, not a separate decision."
            assert sum((D(local_plans[p]["capacity"]) for p in n["capacity_projects"]),D(0))==D(n["capacity"])
            assert sum((D(local_plans[p]["capacity"]) for p in n["pending_projects"]),D(0))==D(n["under_construction"])
            assert sum((D(local_plans[p]["capacity"]) for p in n["new_projects"]),D(0))==D(n["capacity_started"])
        residents=D(a["residents"]);occupied=residents>=old_min
        label="SETTLEMENT" if residents>=display_min else "OUTPOST" if residents>0 else "NONE_HERE"
        present=residents>0 or any(D(a[k])>0 for k in ("site_jobs","inherited_service_jobs","local_jobs"))
        if present:
            grouped["POPULATIONS"]=sorted({surface[p] for p in set(commissioned+active+fps)}|{localrecord[p] for p in localjobs})
            if not grouped["POPULATIONS"]:missing.append(("population",b,y))
            provenance["population_formula_cells"]+=1
        fields={k:a[k] for k in ("residents","site_jobs","inherited_service_jobs","local_jobs","housing_capacity","founders","births","deaths","departures","required_import_tonnes")}
        fields.update(settlement_label=label,founding_year=fy,prior_population_year=y-1 if y>lo else None,
                      basis="Expected headcount, founding, births, deaths and departures are formulas; contributing projects, not separate demographic decisions.",
                      founding_projects=fps,housing_projects=commissioned,base_job_projects=active,local_job_projects=localjobs)
        targets={}
        for t in TARGETS:
            status="PRESENT" if grouped[t] or (t=="POPULATIONS" and present) else "NONE_HERE"
            if t not in ("POPULATIONS","LOCAL_CAPACITY"):
                assert oldstatus[b,y][t]==status
            targets[t]={"status":status,"records":grouped[t]}
            status_count[t][status]+=1
        cb=canon[b]
        snapshot=dict(body=b,year=y,classification=identity["classification"],run_identity_sha256=identity["run_identity_sha256"],run_settings_sha256=identity["run_settings_sha256"],
          world_identity_sha256=identity["world_identity_sha256"],world_settings_sha256=identity["world_settings_sha256"],limit_ids=limit_ids,targets=targets,population=fields,needs=needs[b,y],
          operating_projects=active,pending_local_projects=pending,subtarget_statuses={k:"NOT_MODELED" for k in SNAP["subtarget_statuses"]},
          canon_comparison=dict(year=hi,population=cb["canon_2226_biological"] or None,status=cb["canon_status"],label="comparison only, not used"))
        validate(snapshot,SNAP)
        for t,v in targets.items():
            for rid in v["records"]:
                r=records[rid];assert r["body"]==b and r["start_year"]<=y
                if t!="POPULATIONS":assert r["target"]==t
                provenance[t]+=1
        path=full/b/(str(y)+".json");save(path,snapshot)
        file_rows.append((path.relative_to(H).as_posix(),path.stat().st_size,digest(path)))
        if (b,y) in samples:
            dest=H/"samples"/b/path.name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dest)
        if y in cfg["report_years"]:
            if occupied:
                size[y]["original_occupied"]+=1
                for br in cfg["size_breaks"]:
                    if residents<D(br):size[y]["under_"+br]+=1
                if residents>=D(cfg["size_breaks"][-1]):size[y]["at_least_last"]+=1
            if label!="NONE_HERE":size[y][label]+=1
            if any(v["status"]=="PRESENT" for v in targets.values()) or pending:coverage[y]["any"]+=1
            for t,v in targets.items():coverage[y][t]+=v["status"]=="PRESENT"
# Scan every persisted payload, not just the in-memory source.
for p,schema in [(H/"shared/projects.json",[PROJECT]),(H/"shared/records.json",[RECORD]),(H/"world_identity.json",IDENTITY),(H/"limitations.json",LIMITS),(H/"world_settings.json",SETTINGS)]:
    validate(load(p),schema)
for path,bytes_,hexdigest in file_rows:
    p=H/path;obj=load(p);validate(obj,SNAP);assert p.stat().st_size==bytes_ and digest(p)==hexdigest
    assert all(rid in records for t in obj["targets"].values() for rid in t["records"])
assert len(file_rows)==len(catalog)*len(years) and len(list(full.glob("*/*.json")))==len(file_rows)
assert len(list((H/"samples").glob("*/*.json")))==len(samples)==len(cfg["brief_bodies"])*len(cfg["sample_years"])
for b,y in samples:
    p=H/"samples"/b/(str(y)+".json");validate(load(p),SNAP);assert p.read_bytes()==(full/b/p.name).read_bytes()
injected=load(H/file_rows[0][0]);injected["population"]["hidden_world_field"]="injected"
try:validate(injected,SNAP)
except ValueError:rejected=True
else:raise AssertionError("hidden field accepted")
assert not missing
with (H/"world_manifest.csv").open("w",newline="") as f:
    w=csv.writer(f);w.writerow(["path","bytes","sha256"])
    w.writerows(file_rows)
    for p in [H/"shared/projects.json",H/"shared/records.json",H/"world_identity.json",H/"limitations.json",H/"world_settings.json"]:
        w.writerow([p.relative_to(H).as_posix(),p.stat().st_size,digest(p)])
checks=dict(bodies=len(catalog),sponsors=len(sponsors),years=len(years),body_year_files=len(file_rows),sample_files=len(samples),
    status_counts={t:{s:status_count[t][s] for s in STATUSES} for t in TARGETS},coverage_by_report_year=coverage,
    project_counts=Counter(p["funding_source"] for p in projects.values()),record_counts=Counter(r["target"] for r in records.values()),
    provenance_references=provenance,missing_traces=missing,hidden_field_injection_rejected=rejected,
    scan_files=len(file_rows)+5+len(samples),settlement_sizes={y:dict(size[y]) for y in cfg["report_years"]},
    snapshot_bytes=sum(b for _,b,_ in file_rows),shared_bytes=sum(p.stat().st_size for p in (H/"shared").glob("*.json")))
(H/"world_checks.json").write_bytes(raw(checks));print(json.dumps(checks,indent=2),flush=True)
