"""Verify and archive this run's public outputs. Keep only private rolling restart on VM."""
from pathlib import Path
import sys, json, gzip, shutil, hashlib, csv, subprocess, io
H=Path(__file__).resolve().parent
name=sys.argv[1]
d=H/'runs'/name
def read(f):return json.loads((d/f).read_bytes())
cfg=json.loads((H/'local_demand_settings.json').read_bytes())['growth']
spec=read('input_identity.json')['settings']
if (not any(spec[k] for k in cfg['defaults']) and not spec['control_compare']):
    base=H.parent/cfg['reference_folder']/'runs'/cfg['reference_case']
    def old(f):return subprocess.check_output(['git','-C',str(H.parents[4]),'show',cfg['reference_commit']+':'+str((base/f).relative_to(H.parents[4]))])
    evidence={}
    for f in ('ordered_kernel_digest.json inventory.json inventory.csv cash_blocks.json site_lifecycle.json owner_funding.json owner_decisions.json expansion_decisions.json selection_decisions.json deposit_events.json deposits_yearly.csv owner_body_conservation.csv owner_yearly.csv local_body_year.csv local_need_year.csv local_capacity_projects.json earmark_receipts.json pooled_spending.json sponsor_limit_blocks.json body_year_status.csv targets.csv cumulative_by_year.csv checks.json').split():
        a=old(f);b=(d/f).read_bytes()
        evidence[f]=a==b
    for f in ['yearly.csv','local_yearly.csv','progress_yearly.csv']:
        def norm(blob):
            return [[(k,v) for k,v in row.items() if k not in ('run','current_rss_kib','peak_rss_kib','seconds_this_year','elapsed_seconds')] for row in csv.DictReader(io.StringIO(blob.decode()))]
        evidence[f]=norm(old(f))==norm((d/f).read_bytes())
    for f in ['targets.json','body_year_status.json']:
        def econ(blob):
            v=json.loads(blob)
            for k in ('run_identity_sha256','settings_sha256'):v.pop(k,None)
            return v
        evidence[f]=econ(old(f))==econ((d/f).read_bytes())
    (H/'exact.json').write_text(json.dumps(evidence,indent=2))
    assert all(evidence.values()),[k for k,v in evidence.items() if not v]
for f in sorted(d.iterdir()):
    if not f.is_file() or f.suffix not in ('.json','.csv') or f.stat().st_size<100000:continue
    with f.open('rb') as src,gzip.GzipFile(str(f)+'.gz','wb',compresslevel=5,mtime=0) as dst:shutil.copyfileobj(src,dst)
    with gzip.open(str(f)+'.gz','rb') as src:assert hashlib.file_digest(src,'sha256').digest()==hashlib.sha256(f.read_bytes()).digest()
    f.unlink()
print('ARCHIVED',name,flush=True)
