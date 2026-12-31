"""Hash replay evidence and stage only the authorized reproducible release."""
import csv,hashlib,json,re,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent;ROOT=H.parents[4]
cfg=json.loads((H/"world_settings.json").read_text())
prefix=H.relative_to(ROOT).as_posix()+"/"
top_exclude={"manifest.py","owner_reinvestment_initial.py","report_local.py","report_owner.py","verify_demand.py","verify_local.py","verify_output.py","verify_plumbing.py"}
top={p for p in H.iterdir() if p.is_file() and p.name!="artifact_manifest.csv" and p.name not in top_exclude}
evidence_names={"input_identity.json","ordered_kernel_digest.json","summary.json","checks.json","local_summary.json","control_comparison.json","progress.log","progress_yearly.csv","checkpoint_memory.csv","owner_yearly.csv"}
selected=top|set((H/"samples").glob("*/*.json"))|set((H/"shared").glob("*.json"))
for p in (H/"runs").iterdir():
    if p.is_dir() and p.name!="equivalence":
        selected|={x for x in p.iterdir() if x.is_file() and x.name in evidence_names}
selected|={p for p in (H/"runs").iterdir() if p.is_file() and p.name in {"equivalence.json","hidden_field_test.json","database_hashes.json","results.json","yearly_totals.csv"}}
selected|={p for p in (H/"runs/equivalence").glob("*.json") if p.stat().st_size<=25*2**20}
assert len(list((H/"samples").glob("*/*.json")))==30
# Verify stage has no pre-existing changes; don't add any database or private file.
assert not subprocess.check_output(["git","-C",str(ROOT),"diff","--cached","--name-only"]).strip()
for p in selected:
    assert p.is_file() and p.is_relative_to(H) and p.suffix not in {".pkl",".sqlite",".sqlite3",".db",".tmp",".pyc"} and p.stat().st_size<=25*2**20
    if p.suffix==".log":
        assert not re.search(r"(?i)(?:password|secret|access_token|api_key)\s*[:=]\s*[^\s,]+|https?://[^/\s:@]+:[^/\s@]+@",p.read_text(errors="replace")), f"Potential credential in {p.name}"
# Full snapshots were hashed individually by export_world.py. Reuse their manifest.
entries=[]
for p in sorted(H.rglob("*")):
    if not p.is_file() or p.name=="artifact_manifest.csv" or p.is_relative_to(H/"world"):continue
    with p.open("rb") as f:hexdigest=hashlib.file_digest(f,"sha256").hexdigest()
    entries.append((p.relative_to(H).as_posix(),p.stat().st_size,hexdigest,"COMMIT" if p in selected else "VM_HASH_ONLY"))
with (H/"artifact_manifest.csv").open("w",newline="") as f:
    w=csv.writer(f);w.writerow(["path","bytes","sha256","disposition"]);w.writerows(entries)
selected.add(H/"artifact_manifest.csv")
print("manifest files",len(entries),"stage files",len(selected),"stage MiB",sum(p.stat().st_size for p in selected)/2**20,flush=True)
if "--stage" in sys.argv:
    subprocess.check_call(["git","-C",str(ROOT),"add","-f","--",*[p.relative_to(ROOT).as_posix() for p in sorted(selected)]])
    changes=subprocess.check_output(["git","-C",str(ROOT),"diff","--cached","--name-status"]).decode().splitlines()
    assert len(changes)==len(selected) and all(x.startswith("A\t"+prefix) for x in changes)
    print("Verified staged additions only:",len(changes),flush=True)
