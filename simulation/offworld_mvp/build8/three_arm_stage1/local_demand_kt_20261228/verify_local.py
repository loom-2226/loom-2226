"""Exact economic and ledger comparisons with plumbing, no tolerance."""
from pathlib import Path
import json
from verify_plumbing import compare
H=Path(__file__).resolve().parent
P=H.parent/"plumbing_kt_20261227"
refs={"S0_A0":"control_a0/S0_A0","S0_C":"control_c/S0_C","R0_RET0":"monolithic/MONOLITHIC","R0_RET2":"ret2/RET2"}
result={}
for name,ref in refs.items():
    source=P/ref;run=H/"runs"/name
    if not (run/"summary.json").exists():continue
    check=compare(source,run,require_digest=(source/"ordered_kernel_digest.json").exists())
    result[name]=check
    assert not check["different_raw_files"] and not check["report_differences"] and check["yearly_equal"] and (check["ordered_ledger_and_events"] is None or check["ordered_ledger_and_events"]["identical"]),(name,check)
if (H/"runs"/"R0_RET0"/"summary.json").exists():
    direct=compare(P/"ret0/RET0",H/"runs"/"R0_RET0")
    assert not direct["different_raw_files"] and not direct["report_differences"] and direct["yearly_equal"],direct
    result["R0_RET0_direct"]=direct
(H/"exact_controls.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
