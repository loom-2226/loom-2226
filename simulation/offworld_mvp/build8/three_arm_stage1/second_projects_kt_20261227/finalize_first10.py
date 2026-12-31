"""Read only completed Step 6 evidence; make manifest and concise report."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys,platform,subprocess,csv,importlib.metadata as md
from decimal import Decimal as D,localcontext
from fractions import Fraction
H=Path(__file__).resolve().parent
ROOT=H.parents[4]
def read(p):return json.loads(p.read_text())
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
def describe(p):
    return dict(path=str(p.relative_to(ROOT)),size_bytes=p.stat().st_size,sha256=sha(p))
cfg=read(H/"scenario.json");set6=cfg["step6"];reports=read(H/"results.json")
reports=reports[:10]
assert len(reports)==10
completed={r["name"] for r in reports}
(H/"results_10.json").write_text(json.dumps(reports,indent=2)+"\n")
with (H/"yearly_totals.csv").open() as f:
    chart=[row for row in csv.DictReader(f) if row["run"] in completed]
with (H/"yearly_totals_10.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(chart[0]));w.writeheader();w.writerows(chart)
with localcontext() as ctx:
    ctx.prec=50
    for row in chart:
        for key in ("known_deposit_units","discovered_units"):
            n=Fraction(row[key]);row[key+"_exact"]=row[key];row[key]=str(D(n.numerator)/D(n.denominator))
with (H/"yearly_chart_10.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(chart[0]));w.writeheader();w.writerows(chart)
hashes={"before":set6["expected_database_sha256"],"after":sha(ROOT/"data/LOOM_2226.sqlite3")};assert hashes["before"]==hashes["after"];(H/"database_hashes_10.json").write_text(json.dumps(hashes,indent=2)+"\n")
parity=read(H/"equivalence.json");assert parity["transaction_counts"]==[8798,8798] and parity["event_count"]==290 and parity["first_mismatch"] is None
lines=["# Step 6 — first ten completed cases (partial; remaining runs not yet completed)","",f"World: {cfg['world_id']}; settings SHA-256: {sha(H/'scenario.json')}. The recorded control is {set6['recorded_control_sha256']} (not recomputed).",
    f"Database before: {hashes['before']}; after: {hashes['after']}. Ceres equivalence: {parity['transaction_counts']} transactions, {parity['event_count']} events, first mismatch {parity['first_mismatch']}.",
    "All 90 bodies, 20 sponsors, 2026–2226. The place and settlement layers remain derived, with no economic feedback. Operating-site count is actual sale years plus commissioning; crew uses the unchanged commissioning-to-last-sale interval. Ordinary receipt attribution follows the authored funding rule.",
    f"Funding: {set6['funding_rule']}",f"Discovery: {set6['discovery_placeholders']}. All deposits are authored annual-quantity equivalents; no hidden amounts used.",
    "Hidden-world metadata only: generated_world.py 435–463 has water-bearing deposit mass/concentration by generated feature. No complete quantitative body × resource-family ledger exists. Body-level family flags have no quantities.",
    "", "| Run | First | Further | Max/body | Max/body-family | Exh. pools | Discovered | Last start | Committed | Returned | Refilled | Earmarked | Spent earmarked | Operating 2226 | Crew | Residents | Settlements | Sponsor-limit blocks | Cash-blocked sites |",
    "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for x in reports:
    vals=[x["name"],x["first_projects"],x["further_projects"],x["highest_body_count"],x["highest_body_family_count"],len(x["exhausted_deposits"]),x["total_discovered"],x["last_start_year"],*(str(D(x[k]).quantize(D("0.001"))) for k in ("committed","returned","refilled","earmarked","earmarked_spent")),x["sites_operating_2226"],x["crew_2226"],str(D(x["residents_2226"]).quantize(D("0.001"))),x["settlements_2226"],x["blocked_only_by_sponsor_limit"],len(x["cash_blocked_sites"])]
    lines.append("| "+" | ".join(map(str,vals))+" |")
for case in ("A0","C"):
    a=H/("S0_"+case)/"settlement"/"yearly.csv";b=H.parent/"settlement_layer_kt_20261227"/case/"yearly.csv"
    assert a.read_bytes()==b.read_bytes()
    lines.append(f"\nS0 {case} settlement yearly CSV exactly identical to Step 5; SHA256 {sha(a)}.")
lines+=["","## Per-run details",""]
for x in reports:
    name=x["name"];lines += [f"### {name}",f"- Settings: {x['settings']}; identity {x['identity']}.",f"- Further by family: {x['further_by_family']}; body/family project-count spread (nonzero): {x['body_family_spread']}; zero combinations {x['inventory_checks']['body_catalog_count']*len(cfg['material_families'])-len(x['project_count_per_body_family'])}.",
        f"- Further bodies by owner type: {x['further_bodies_by_owner_type']}.",f"- Exhausted shared deposits: {x['exhausted_deposits']}; ever exhausted: {x['ever_exhausted_deposits']}.",f"- Cash-blocked profitable projects: {x['cash_blocked_sites']}.",f"- Pooled expansion spending: {x['pooled_expansion_spent']}.",
        f"- Place statuses: {x['place']['status_counts']}. Missing references: {x['place']['untraced_records']}; missing flight-time bodies: {x['place']['missing_reference_time_bodies']}. Hidden injections rejected: {x['place']['hidden_injections_rejected']}.",
        f"- Occupied settlements: {x['settlement']['occupied_bodies']}; settlement stock residual: {x['settlement']['residual']}. Required imports not delivered or binding.",
        f"- Runtime {x['runtime_seconds']:.2f} s; full raw evidence in {name}/.\n"]
    if not x["settings"]["second_projects_enabled"]:lines.append(f"- Step 4 comparison: {read(H/name/'control_comparison.json')}.")
(H/"REPORT_10.md").write_text("\n".join(lines)+"\n")
# Committed source inputs identified by Git revision as well as explicit critical file hashes.
inputs=[ROOT/"data/LOOM_2226.sqlite3",H.parent/"site_life_kt_20261227"/"scenario.json",H.parent/"settlement_layer_kt_20261227"/"settings.json"]
for src in ("A0","C"):
    inputs += [H.parent/"site_life_kt_20261227"/"replay_evidence"/(src+".json.gz")]
    inputs += [H.parent/"site_life_kt_20261227"/src/f for f in ("inventory.json","site_lifecycle.json","cash_blocks.json")]
for p in (H.parent/"moon_price_precedence_kt_20261023").glob("*.json"):inputs.append(p)
place_cfg=read(H/"place_settings.json")
pinned_inputs=[]
for name,relative in place_cfg["inputs"].items():
    path=H.parent/relative
    if name=="replay_report":
        if path.is_file():inputs.append(path)
        else:raise FileNotFoundError(path)
    else:
        raw=subprocess.check_output(["git","-C",str(ROOT),"show",place_cfg["source_commit"]+":"+str(path.relative_to(ROOT))])
        pinned_inputs.append(dict(name=name,path=str(path.relative_to(ROOT)),revision=place_cfg["source_commit"],size_bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
manifest=dict(pinned_place_inputs=pinned_inputs,source_revision=set6["source_step4_commit"],step5_revision=set6["source_step5_commit"],python=sys.version,platform=platform.platform(),
    packages={k:md.version(k) for k in ("numpy","numba","spiceypy","psycopg") if any(d.metadata["Name"].lower()==k for d in md.distributions())},inputs=[describe(p) for p in inputs],
    files=[],external="Existing runtime VM PostgreSQL service, world ID and metadata identity are recorded per run; credentials never included; original DB stays external.")
for p in sorted(H.rglob("*")):
    rel=p.relative_to(H)
    allowed=(len(rel.parts)==1 and p.name not in {"results.json","yearly_totals.csv","database_hashes.json","manifest_10.json","REPRODUCE.md"} or rel.parts[0] in completed or rel.parts[0]=="equivalence")
    if allowed and p.is_file() and p.suffix!=".log" and "__pycache__" not in p.parts:
        d=describe(p);d["commit_raw"]=d["size_bytes"]<=set6["raw_file_limit_bytes"];manifest["files"].append(d)
(H/"manifest_10.json").write_text(json.dumps(manifest,indent=2)+"\n")
(H/"REPRODUCE.md").write_text(f"""# Step 6 reproduction — first ten cases only

Use draft PR 427 with the Step 4 and 5 source commits present. Existing VM environment, no installs or downloads. From the repository root:

    export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
    /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/second_projects_kt_20261227/run_second.py
    /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/second_projects_kt_20261227/finalize_first10.py

This snapshot contains exactly the first ten completed runs; the E high-discovery case was still running when the snapshot was prepared. To reproduce just this snapshot, run the runner and stop after the first ten cases before the next case finishes; do not treat the full replacement case as completed. Run detached if executing on the VM. The development sweep was resumed with --resume after three completed cases; only copied audit and travel-reference checks were corrected. The completed controls and full-price case were retained. For a clean reproduction, use the commands above without --resume. All settings supplied in scenario.json, copied place_settings.json and settings.json; no hidden quantities are read or used. The prior Git baseline is pinned to 1a0370157843c78ab65ccfc1b70f368112be5007. Step 4 is {set6['source_step4_commit']}, Step 5 is {set6['source_step5_commit']}. Existing price, travel and frozen kernel files referenced by these commits are unchanged. The runtime service must already contain the authored world ID {cfg['world_id']}. No credential values or logs committed. Database external, byte size and SHA in manifest_10.json.

Python: {sys.version}. Package versions: {manifest['packages']}.
Run times (seconds): {[(r['name'],r['runtime_seconds']) for r in reports]}.
See manifest_10.json for file sizes and hashes. Files over {set6['raw_file_limit_bytes']} bytes remain on VM with hash/size only. Exact fractions in known deposits are expressed as numerator/denominator where necessary; yearly_chart.csv additionally has decimal display values and exact columns. The inherited raw report filename contains sales_4 regardless of actual schedule; input_identity.json and report scenario are authoritative. Population and place models are derived only. No new tolerance. Existing inherited Decimal precision/check retained.
""")
print("REPORT_AND_MANIFEST",len(reports),len(manifest["files"]),"oversize",[(x["path"],x["size_bytes"]) for x in manifest["files"] if not x["commit_raw"]])

