"""Verify and archive this run's public outputs. Keep only private rolling restart on VM."""
from pathlib import Path
import sys, json, gzip, shutil, hashlib, csv, subprocess, io
H=Path(__file__).resolve().parent
name=sys.argv[1]
d=H/'runs'/name
def read(f):return json.loads((d/f).read_bytes())
cfg=json.loads((H/'local_demand_settings.json').read_bytes())['growth']
spec=read('input_identity.json')['settings']
if spec["market_reference"]:
    market=json.loads((H/'local_demand_settings.json').read_bytes())['market']
    base=H.parent/market['reference_folder']/'runs'/spec['market_reference']
    def old(f):
        rel=str((base/f).relative_to(H.parents[4]))
        proc=subprocess.run(['git','-C',str(H.parents[4]),'show',market['reference_commit']+':'+rel],capture_output=True)
        if proc.returncode==0:return proc.stdout
        return gzip.decompress(subprocess.check_output(['git','-C',str(H.parents[4]),'show',market['reference_commit']+':'+rel+'.gz']))
    evidence={}
    names=('ordered_kernel_digest.json inventory.json inventory.csv cash_blocks.json site_lifecycle.json owner_funding.json owner_decisions.json expansion_decisions.json selection_decisions.json deposit_events.json deposits_yearly.csv owner_body_conservation.csv owner_yearly.csv local_body_year.csv local_need_year.csv local_capacity_projects.json earmark_receipts.json pooled_spending.json sponsor_limit_blocks.json cumulative_by_year.csv checks.json').split()
    if spec['A'] or spec['C'] or spec["shared_demand"]:names+=['changes.json','additions.json','choices.json','annual.json','maintenance.json','price_rows.json']
    else:names+=['body_year_status.csv','targets.csv']
    if spec["shared_demand"]:names+=["market_yearly.csv","market_offers.json"]
    for f in names:evidence[f]=old(f)==(d/f).read_bytes()
    for f in ['yearly.csv','local_yearly.csv','progress_yearly.csv']:
        def norm(blob):
            return [[(k,v) for k,v in row.items() if k not in ('run','current_rss_kib','peak_rss_kib','seconds_this_year','elapsed_seconds')] for row in csv.DictReader(io.StringIO(blob.decode()))]
        evidence[f]=norm(old(f))==norm((d/f).read_bytes())
    if not (spec['A'] or spec['C'] or spec["shared_demand"]):
        for f in ['targets.json','body_year_status.json']:
            def econ(blob):
                v=json.loads(blob)
                for k in ('run_identity_sha256','settings_sha256'):v.pop(k,None)
                return v
            evidence[f]=econ(old(f))==econ((d/f).read_bytes())
    f=next(d.glob('*_report.json')).name
    a=json.loads(old(f));b=read(f)
    for v in (a,b):v.pop("runtime_seconds",None)
    evidence["full_report"]=a==b
    (d/'exact_control.json').write_text(json.dumps(evidence,indent=2))
    assert all(evidence.values()),[k for k,v in evidence.items() if not v]
for f in sorted(d.iterdir()):
    if not f.is_file() or f.suffix not in ('.json','.csv') or f.stat().st_size<100000:continue
    with f.open('rb') as src,gzip.GzipFile(str(f)+'.gz','wb',compresslevel=5,mtime=0) as dst:shutil.copyfileobj(src,dst)
    with gzip.open(str(f)+'.gz','rb') as src:assert hashlib.file_digest(src,'sha256').digest()==hashlib.sha256(f.read_bytes()).digest()
    f.unlink()
print('ARCHIVED',name,flush=True)
