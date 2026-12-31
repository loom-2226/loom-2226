"""Exact C0 comparison with the committed B6 public artifacts and retained digest."""
import csv,gzip,json,io,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent;root=H.parents[4]
old=H.parent/'capital_kt_20261229'/'runs'/'H0';new=H/'runs'/'H0'
def oldbytes(name):
    return subprocess.check_output(['git','-C',str(root),'show','d8e4068e:'+str((old/name).relative_to(root))])
def compare(name):
    a=oldbytes(name);b=(new/name).read_bytes()
    if name.endswith('.gz'):a=gzip.decompress(a);b=gzip.decompress(b)
    if name.endswith('.json'):return json.loads(a)==json.loads(b)
    if '.csv' in name:
        def norm(v):return [{k:x for k,x in r.items() if k not in ('run','current_rss_kib','peak_rss_kib','elapsed_seconds','seconds_this_year')} for r in csv.DictReader(io.StringIO(v.decode()))]
        return norm(a)==norm(b)
    return a==b
files=['ordered_kernel_digest.json','local_body_year.csv.gz','owner_body_conservation.csv.gz','institutional_payments.csv.gz','sponsor_budget_year.csv.gz','housing_growth.csv.gz','growth_yearly.csv','market_yearly.csv.gz','market_offers.json.gz','settlement_programs.json','program_years.json.gz']
result={f:compare(f) for f in files}
(new/'bundle_exact_gate_G7.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(result.values()),result
print('H0 EXACT COMMITTED H0',result,flush=True)
