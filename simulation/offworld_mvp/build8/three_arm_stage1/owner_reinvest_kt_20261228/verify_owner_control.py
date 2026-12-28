"""Verify the new control against the committed D1 data, not a replay approximation."""
import json,subprocess,csv,io
from pathlib import Path
from fractions import Fraction as F
H=Path(__file__).resolve().parent
cfg=json.loads((H/"local_demand_settings.json").read_text())
root=H.parents[4]
src=cfg["owner_reinvestment"]
prefix=str((H.parent/src["source_folder"]).relative_to(root))+"/runs/D1/"
def old(f):return subprocess.check_output(["git","-C",str(root),"show",src["source_commit"]+":"+prefix+f])
run=H/"runs/O0"
raw=["ordered_kernel_digest.json","inventory.csv","inventory.json","site_lifecycle.json","selection_decisions.json","expansion_decisions.json","earmark_receipts.json","pooled_spending.json","cash_blocks.json","sponsor_limit_blocks.json","deposit_events.json","deposits_yearly.csv","local_body_year.csv","local_need_year.csv","local_capacity_projects.json","targets.csv","body_year_status.csv"]
differences=[f for f in raw if old(f)!=(run/f).read_bytes()]
a=json.loads(old("share_1_price_x1_sales_4_report.json"));b=json.loads((run/"share_1_price_x1_sales_4_report.json").read_bytes())
report_diff=[k for k in set(a)|set(b) if k not in ("runtime_seconds","source_authored_scenario_sha256") and a.get(k)!=b.get(k)]
aa=list(csv.DictReader(io.StringIO(old("yearly.csv").decode())));bb=list(csv.DictReader((run/"yearly.csv").open()))
keys=set(aa[0])-{"run","current_rss_kib","peak_rss_kib"}
annual=[a["year"] for a,b in zip(aa,bb) if any(a[k]!=b[k] for k in keys)]
assert len(aa)==len(bb)
la=list(csv.DictReader(io.StringIO(old("local_yearly.csv").decode())))
lb=list(csv.DictReader((run/"local_yearly.csv").open()))
lk=set(la[0])-{"current_rss_kib","peak_rss_kib"}
local_annual=[a["year"] for a,b in zip(la,lb) if any(a[k]!=b[k] for k in lk)]
assert len(la)==len(lb)
out=dict(compared_raw_files=len(raw),different_raw_files=differences,report_differences=report_diff,annual_differences=annual,local_annual_differences=local_annual,ordered_ledger_and_events_equal="ordered_kernel_digest.json" not in differences)
(H/"exact_O0.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out),flush=True)
assert not differences and not report_diff and not annual and not local_annual
