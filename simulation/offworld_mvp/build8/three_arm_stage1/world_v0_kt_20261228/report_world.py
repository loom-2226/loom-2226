"""Generate the requested report and exercise all three reader commands."""
import csv,hashlib,json,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent
def j(p):return json.loads((H/p).read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
cfg=j("world_settings.json");c=j("world_checks.json");i=j("world_identity.json");o=j("exact_O1.json");eq=j("runs/equivalence.json")
db=(H.parents[4]/"data/LOOM_2226.sqlite3");before=j("runs/database_hashes.json")["before"];after=sha(db)
assert before==after==j("local_demand_settings.json")["step6"]["expected_database_sha256"]
(H/"database_hashes.json").write_text(json.dumps(dict(before=before,after=after),indent=2)+"\n")
control=j("runs/O1/input_identity.json")["recorded_control_hash"]
assert control==j("local_demand_settings.json")["step6"]["recorded_control_sha256"]
assert not o["differences"] and not c["missing_traces"] and c["hidden_field_injection_rejected"]
assert c["body_year_files"]==c["bodies"]*c["years"]
def command(*args):
    return subprocess.check_output([sys.executable,"-B",str(H/"reader.py"),*map(str,args)],text=True)
bodies=cfg["brief_bodies"];ys=cfg["brief_years"]
briefs=[]
for b in bodies:
    for y in ys:
        printed=command("brief",b,y);assert printed.startswith(f"{b} {y} ")
        briefs.append((b,y,printed))
cmp=command("compare",bodies[0],ys[0],ys[-1]);yr=command("year",ys[-1])
assert cmp.startswith(bodies[0]+":")
assert yr.startswith(str(ys[-1])+" — "+str(c["coverage_by_report_year"][str(ys[-1])]["any"])+" bodies")
(H/"reader_compare.txt").write_text(cmp);(H/"reader_year.txt").write_text(yr)
(H/"reader_checks.json").write_text(json.dumps(dict(brief_commands=len(briefs),compare_command=1,year_command=1,briefs=[dict(body=b,year=y,sha256=hashlib.sha256(x.encode()).hexdigest()) for b,y,x in briefs]),indent=2)+"\n")
out=["# Experimental noncanon version 0 — O1", "",
     f"Source commit {cfg['source_commit']}; {c['bodies']} bodies, {c['sponsors']} sponsors, {c['years']} years. No economic change. All snapshots have all five targets plus local capacity. Read-only world export; no Wayfarer integration.",
     f"Run identity: {i['run_identity_sha256']}; world identity: {i['world_identity_sha256']}; settings SHA-256: {i['world_settings_sha256']}.",
     f"Body-year files {c['body_year_files']:,}; samples {c['sample_files']}; allow-list scans {c['scan_files']:,}; hidden injection rejected; missing project/decision/owner/funding traces {len(c['missing_traces'])}.",
     f"Snapshot size {c['snapshot_bytes']/2**20:.2f} MiB; shared tables {c['shared_bytes']/2**20:.2f} MiB; combined {(c['snapshot_bytes']+c['shared_bytes'])/2**20:.2f} MiB. Full snapshots stay on VM; generator, manifest, shared tables and 30 samples committed.",
     "", "## Controls",
     "- Corrected O0: 17 raw files, ordered transactions/events and annual records exactly reproduce D1.",
     "- Corrected S0_A0 and S0_C: original Step 4 economic, commissioning, lifecycle, decision and cash block comparisons exact (authored metadata separately recorded).",
     f"- Ceres: {eq['transaction_counts']} transactions, {eq['event_count']} events, ordered zero tolerance.",
     f"- Corrected O1: {len(o['comparison'])} comparisons, zero differences; {o['ordered_kernel_digest']['transactions']['count']:,} transactions and {o['ordered_kernel_digest']['kernel.events']['count']:,} kernel events in exact order. Only execution timing/RSS and operational logs excluded.",
     "- New owner and local account conservation exact zero. Inherited whole-kernel residuals remain nonzero (O1 maximum absolute 4.00E-27); no tolerance added or inherited check changed.",
     f"- DB before: {before}",f"- DB after: {after}",f"- Recorded control comparison, not recomputation: {control}",
     "", "## Targets and provenance", "", "|Target|PRESENT cells|NONE_HERE|NOT_MODELED|Shared records / formula cells|Reference uses|","|---|---:|---:|---:|---:|---:|"]
for t,s in c["status_counts"].items():
    count=c["record_counts"].get(t,c["provenance_references"]["population_formula_cells"] if t=="POPULATIONS" else 0)
    out.append(f"|{t}|{s['PRESENT']}|{s['NONE_HERE']}|{s['NOT_MODELED']}|{count}|{c['provenance_references'].get(t,0)}|")
out+=["",f"Funding: {c['project_counts']}. Initial mines have sponsor/financier funding, linked FINANCE transaction refs and paid study, not falsely labelled returned earnings. Subsequent mines have the two actual funding routes; local capacity uses settlement investment. All shared records carry project/start-decision/owner/funding; orbital nodes also carry trigger-sale and contributing project refs. Population and need records are formula aggregates, not independent decisions. Their exact contributing installed, active, founding and pending project links and prior population are explicit; a local job is not allocated to a fictional individual project. No precise facilities, independent institutions, ship movements or delivered imports are modeled.",
      "", "## Population sizes (cumulative counts below each breakpoint)", "",
      f"PLACEHOLDER display rule: at least {cfg['settlement_min_expected_residents']} expected residents = settlement; positive smaller stock = outpost. The original occupied-body rule (at least one expected resident) is unchanged. Crew-only sites are not resident settlements. No population changed.",
      "", "|Year|Original occupied|Under 2|Under 10|Under 50|Under 200|200+|Outposts|Settlements|","|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for y in cfg["report_years"]:
    a=c["settlement_sizes"][str(y)]
    vals=[y,a.get("original_occupied",0),*[a.get("under_"+x,0) for x in cfg["size_breaks"]],a.get("at_least_last",0),a.get("OUTPOST",0),a.get("SETTLEMENT",0)]
    out.append("|"+"|".join(map(str,vals))+"|")
out+=["","## Authored settings (display only)", "",json.dumps(cfg,indent=2),"","O1 economic settings and table (unchanged):",json.dumps(j("runs/O1/input_identity.json")["settings"],indent=2),json.dumps(j("runs/O1/input_identity.json")["family_price_table"],indent=2),
      "", "## Reader tests", f"{len(briefs)} briefs, compare and year commands executed. All text below is verbatim reader output; canon population is comparison only, not used."]
for b,y,printed in briefs:out+=["",f"### {b} {y}","","```text",printed.rstrip(),"```"]
(H/"REPORT.md").write_text("\n".join(out)+"\n")
print("Reader tests",len(briefs),"briefs, compare, year; report bytes",(H/"REPORT.md").stat().st_size)
print("FINAL DB",before,after,"WORLD",i["world_identity_sha256"])
