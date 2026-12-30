"""Exact C0 comparison with the committed B6 public artifacts and retained digest."""
import csv,gzip,json,io,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent;root=H.parents[4]
old=H.parent/'trade_kt_20261230'/'runs'/'M7';new=H/'runs'/'N0'
def oldbytes(name):
    return (old/name).read_bytes()
def compare(name):
    if name.removesuffix('.gz').endswith('.json'):
        import hashlib
        def digest(path):
            opener=gzip.open if name.endswith('.gz') else open
            with opener(path,'rt') as f:x=json.load(f)
            h=hashlib.sha256()
            for chunk in json.JSONEncoder(sort_keys=True,separators=(',',':')).iterencode(x):h.update(chunk.encode())
            return h.hexdigest()
        return digest(old/name)==digest(new/name)
    a=oldbytes(name);b=(new/name).read_bytes()
    if name.endswith('.gz'):a=gzip.decompress(a);b=gzip.decompress(b)
    if '.csv' in name:
        def norm(v):return [{k:x for k,x in r.items() if k not in ('run','current_rss_kib','peak_rss_kib','elapsed_seconds','seconds_this_year')} for r in csv.DictReader(io.StringIO(v.decode()))]
        return norm(a)==norm(b)
    return a==b
files=['ordered_kernel_digest.json','local_body_year.csv.gz','owner_body_conservation.csv.gz','institutional_payments.csv.gz','sponsor_budget_year.csv.gz','housing_growth.csv.gz','growth_yearly.csv','market_yearly.csv.gz','market_offers.json.gz','settlement_programs.json','program_years.json.gz','trade_records.json.gz','migration_body_year.csv.gz']
result={f:compare(f) for f in files}
(new/'bundle_exact_gate_M7.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(result.values()),result
print('N0 EXACT M7',result,flush=True)
