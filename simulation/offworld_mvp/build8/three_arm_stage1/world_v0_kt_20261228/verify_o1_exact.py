"""Part A only: compare exact replay records with the pinned committed O1."""
import csv, hashlib, io, json, subprocess
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[4]
SOURCE = H.parent / "owner_reinvest_kt_20261228"
PIN = "eac7fff29b15c63aaac2c84ebb290f1025397821"
base = SOURCE.relative_to(ROOT).as_posix()
def old(path):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", PIN+":"+base+"/"+path])
def read(path):
    return json.loads(path.read_bytes())
def sha(b):
    return hashlib.sha256(b).hexdigest()

manifest = {r["path"]: r for r in csv.DictReader(io.StringIO(old("manifest.csv").decode()))}
prefix = "runs/O1/"
files = [p[len(prefix):] for p in manifest if p.startswith(prefix) and manifest[p]["disposition"] in ("COMMIT", "OVER_25_MB_HASH_ONLY")]
# Use the Git tree as the authoritative committed file list, regardless of manifest labels.
tracked = subprocess.check_output(["git","-C",str(ROOT),"ls-tree","-r","--name-only",PIN,base+"/"+prefix]).decode().splitlines()
files = sorted(set(files) | {p.split(base+"/"+prefix,1)[1] for p in tracked})
report = next(p[len(prefix):] for p in manifest if p.startswith(prefix) and p.endswith("_report.json"))
files = sorted(set(files)|{report})
run = H/"runs"/"O1"
operational = {"checkpoint_memory.csv","progress.log"}
csv_excludes = {
    "yearly.csv": {"current_rss_kib","peak_rss_kib"},
    "local_yearly.csv": {"current_rss_kib","peak_rss_kib"},
    "progress_yearly.csv": {"seconds_this_year","elapsed_seconds","current_rss_kib","peak_rss_kib"},
}
json_excludes = {
    "summary.json": {("runtime_seconds",),("peak_rss_kib",),("settlement","peak_rss_kib"),("settlement","final_year","current_rss_kib"),("settlement","final_year","peak_rss_kib")},
    "local_summary.json": {("peak_rss_kib",),("final_year","current_rss_kib"),("final_year","peak_rss_kib")},
    report: {("runtime_seconds",)}
}
def csv_value(raw, exclusions):
    reader = csv.DictReader(io.StringIO(raw.decode()))
    fields = [k for k in reader.fieldnames if k not in exclusions]
    return fields, [[row[k] for k in fields] for row in reader]
def json_value(raw, exclusions):
    obj = json.loads(raw)
    for path in exclusions:
        parent = obj
        for key in path[:-1]:
            parent = parent[key]
        del parent[path[-1]]
    return obj

comparisons = []
for name in files:
    if name in operational:
        continue
    key = prefix+name
    if name == report:
        original = (SOURCE/key).read_bytes()
        assert sha(original)==manifest[key]["sha256"] and len(original)==int(manifest[key]["bytes"]), "Original oversized report hash mismatch"
    else:
        original = old(key)
    new = (run/name).read_bytes()
    if name in csv_excludes:
        same = csv_value(original,csv_excludes[name])==csv_value(new,csv_excludes[name])
        mode = "exact ordered rows excluding execution timing/RSS"
    elif name in json_excludes:
        same = json_value(original,json_excludes[name])==json_value(new,json_excludes[name])
        mode = "exact JSON excluding execution timing/RSS"
    else:
        same = original==new
        mode = "byte exact"
    row = dict(file=name, mode=mode, equal=same, original_sha256=sha(original), replay_sha256=sha(new))
    if not same and name in json_excludes:
        a,b=json_value(original,json_excludes[name]),json_value(new,json_excludes[name])
        if isinstance(a,dict) and isinstance(b,dict):
            row["differing_top_level_keys"]=sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))
    comparisons.append(row)

out=dict(reference_commit=PIN, comparison=comparisons, differences=[x["file"] for x in comparisons if not x["equal"]],
         operational_only_files=sorted(operational), excluded_csv_fields={k:sorted(v) for k,v in csv_excludes.items()},
         excluded_json_paths={k:sorted(".".join(p) for p in v) for k,v in json_excludes.items()},
         ordered_kernel_digest=read(run/"ordered_kernel_digest.json"))
(H/"exact_O1.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(dict(compared=len(comparisons),differences=out["differences"],ordered_digest=out["ordered_kernel_digest"])),flush=True)
assert not out["differences"], "O1 difference: STOP before export"
