"""Exact B0 comparison with the committed A6 public artifacts and retained digest."""
import csv,gzip,json,io,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent;root=H.parents[4]
old=H.parent/'growth_kt_20261229'/'runs'/'A6';new=H/'runs'/'B0'
def oldbytes(name):
    return subprocess.check_output(['git','-C',str(root),'show','16a52a1bf930e491042fd8a3896b7e60923fc034:'+str((old/name).relative_to(root))])
def compare(name):
    a=oldbytes(name);b=(new/name).read_bytes()
    if name.endswith('.gz'):a=gzip.decompress(a);b=gzip.decompress(b)
    if name.endswith('.json'):return json.loads(a)==json.loads(b)
    if '.csv' in name:
        def norm(v):return [{k:x for k,x in r.items() if k not in ('run','current_rss_kib','peak_rss_kib','elapsed_seconds','seconds_this_year')} for r in csv.DictReader(io.StringIO(v.decode()))]
        return norm(a)==norm(b)
    return a==b
files=['ordered_kernel_digest.json','local_body_year.csv.gz','owner_body_conservation.csv.gz','institutional_payments.csv.gz','sponsor_budget_year.csv.gz','housing_growth.csv.gz','growth_yearly.csv']
result={f:compare(f) for f in files}
(new/'bundle_exact_gate_A6.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(result.values()),result
print('B0 EXACT A6',result,flush=True)
