"""Report the unchanged inherited whole-kernel decimal diagnostic separately."""
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
import csv,json
H=Path(__file__).resolve().parent
rows=[];summary={}
for p in sorted((H/"runs").glob("*/*_report.json")):
    report=json.loads(p.read_text());name=p.parent.name
    if "annual_diagnostics" not in report:continue
    residuals=[(x["year"],x.get("unrounded_money_residual_after_inflow")) for x in report["annual_diagnostics"]]
    counts=Counter(str(D(v)) for y,v in residuals if v is not None and D(v)!=0)
    vals=[D(v) for y,v in residuals if v is not None]
    summary[name]=dict(nonzero_count=sum(counts.values()),exact_nonzero_values=dict(counts),max_absolute=str(max(map(abs,vals),default=D(0))))
    rows += [dict(run=name,year=y,inherited_callback_residual=v if v is not None else "NO_CALLBACK") for y,v in residuals]
with (H/"inherited_kernel_residuals.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["run","year","inherited_callback_residual"]);w.writeheader();w.writerows(rows)
(H/"inherited_kernel_residual_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,indent=2))
