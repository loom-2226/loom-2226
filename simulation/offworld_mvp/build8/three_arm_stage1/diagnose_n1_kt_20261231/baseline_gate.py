"""Exact N1/P0 comparison; only appended observation columns excluded."""
import csv,gzip,json,hashlib,io
from pathlib import Path
H=Path(__file__).resolve().parent;old=H.parent/'workfamily_combined_kt_20261230'/'runs'/'N1';new=H/'runs'/'P0'
def locate(d,n):
 p=d/n
 return p if p.exists() else d/(n+'.gz')
def op(d,n):
 p=locate(d,n)
 return gzip.open(p,'rt') if p.suffix=='.gz' else p.open()
def compare(n):
 with op(old,n) as a,op(new,n) as b:
  if n.endswith('.csv'):
   from itertools import zip_longest
   A,B=csv.DictReader(a),csv.DictReader(b)
   keys=[k for k in A.fieldnames if k not in ('run','current_rss_kib','peak_rss_kib','elapsed_seconds','seconds_this_year')]
   assert set(keys)<=set(B.fieldnames)
   return all(x is not None and y is not None and all(x[k]==y[k] for k in keys) for x,y in zip_longest(A,B))
  if n.endswith('.json'):
   return json.load(a)==json.load(b)
  return a.read()==b.read()
files=['ordered_kernel_digest.json','local_body_year.csv','owner_body_conservation.csv','institutional_payments.csv','sponsor_budget_year.csv','housing_growth.csv','growth_yearly.csv','market_yearly.csv','market_offers.json','settlement_programs.json','program_years.json','trade_records.json','migration_body_year.csv','workfamily_body_year.csv']
result={n:compare(n) for n in files}
(new/'bundle_exact_gate_N1.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(result.values()),result
print('P0 EXACT N1',result,flush=True)

