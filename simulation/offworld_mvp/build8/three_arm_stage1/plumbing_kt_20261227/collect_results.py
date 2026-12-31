"""Collect exact measured metrics and hash raw files without loading checkpoints."""
from pathlib import Path
import csv,hashlib,json,sys,subprocess,re
from collections import Counter
from decimal import Decimal as D
from verify_plumbing import actual_prices
H=Path(__file__).resolve().parent
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        while block:=f.read(1024*1024):h.update(block)
    return h.hexdigest()
def load(p):return json.loads(p.read_text())
def readcsv(p):
    with p.open() as f:return list(csv.DictReader(f))
def writecsv(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    cfg=load(H/"plumbing_settings.json")
    summaries=[];annual=[];checkpoint=[];metrics=[];stress={}
    case_paths=[p.parent for p in H.glob("*/*/input_identity.json")]
    for p in sorted(case_paths):
        identity=load(p/"input_identity.json")
        label=str(p.relative_to(H))
        progress=readcsv(p/"progress_yearly.csv")
        chk=readcsv(p/"checkpoint_memory.csv")
        checkpoint.extend(dict(case=label,**r) for r in chk)
        summary=p/"summary.json"
        if summary.exists():
            x=load(summary);summaries.append(dict(case=label,**x))
            yearly=readcsv(p/"yearly.csv")
            annual.extend(dict(case=label,**r) for r in yearly)
            metrics.append(dict(case=label,price_multiplier=x["settings"]["price_multiplier"],
                retention_years=x["settings"]["retention_years"],first_projects=x["first_projects"],
                further_projects=x["further_projects"],sites_operating_2226=x["sites_operating_2226"],
                residents_2226=x["residents_2226"],blocked_site_years=sum(int(r["blocked_sites"]) for r in yearly),
                unique_profitable_cash_blocked_sites=len(x["cash_blocked_sites"]),
                peak_rss_kib=x["peak_rss_kib"],
                max_checkpoint_peak_increase_kib=max(int(r["peak_after_kib"])-int(r["peak_before_kib"]) for r in chk),
                runtime_seconds=x["runtime_seconds"],last_year=progress[-1]["year"]))
        if p.parent.name=="stress":
            log=(H/"stress.log").read_text()
            wallpeak=re.findall(r"Maximum resident set size \(kbytes\):\s*(\d+)",log)
            stress=dict(settings=identity["settings"],last_year=progress[-1]["year"],projects=progress[-1]["projects_started_so_far"],
                        elapsed_seconds=progress[-1]["elapsed_seconds"],last_year_peak_kib=progress[-1]["peak_rss_kib"],
                        process_peak_kib=wallpeak[-1] if wallpeak else None,
                        completed=summary.exists(),last_checkpoint=max((int(q.stem.split("_")[-1]) for q in p.glob("checkpoint_*.pkl")),default=None),
                        signal_9="signal 9" in log or "Killed" in log)
            if summary.exists():stress["prices_verified"]=actual_prices(p)
    writecsv(H/"run_metrics.csv",metrics);writecsv(H/"yearly_all_completed.csv",annual);writecsv(H/"checkpoint_memory_all.csv",checkpoint)
    (H/"stress_result.json").write_text(json.dumps(stress,indent=2)+"\n")
    (H/"results_all_completed.json").write_text(json.dumps(summaries,indent=2)+"\n")
    print("STRESS",json.dumps(stress));print("COMPLETED",len(summaries))
    print("METRICS",json.dumps(metrics))
    # Preserve all artifacts by hash; do not publish private checkpoint objects
    # or oversized raw reports. No Git operations in this script.
    ignores=["__pycache__/","*.pyc","checkpoint_*.pkl","checkpoint_*.tmp"]
    manifest=[]
    limit=cfg["step6"]["raw_file_limit_bytes"]
    for p in sorted(H.rglob("*")):
        if not p.is_file() or p.name in ("manifest.json",".gitignore"):continue
        size=p.stat().st_size; rel=p.relative_to(H).as_posix()
        private=p.name.startswith("checkpoint_") and p.suffix in (".pkl",".tmp")
        oversized=size>limit
        if oversized and not private:ignores.append("/"+rel)
        disposition="VM_PRIVATE_CHECKPOINT" if private else "VM_OVERSIZE" if oversized else "COMMIT"
        manifest.append(dict(path=rel,bytes=size,sha256=sha(p),disposition=disposition))
    (H/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    (H/".gitignore").write_text("\n".join(ignores)+"\n")
if __name__=="__main__":main()
