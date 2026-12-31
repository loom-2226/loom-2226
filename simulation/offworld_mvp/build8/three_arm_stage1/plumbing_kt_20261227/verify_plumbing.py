"""Exact comparisons; only explicit identity/timing fields are excluded."""
from pathlib import Path
import json,csv
from decimal import Decimal as D
H=Path(__file__).resolve().parent
OLD=H.parent/"second_projects_kt_20261227"
def load(p):return json.loads(p.read_text())
def report(p):return load(next(p.glob("*_report.json")))
def rows(p):
    with p.open() as f:return list(csv.DictReader(f))
def actual_prices(p):
    ident=load(p/"input_identity.json")
    table=ident["family_price_table"]
    count=0
    for project in report(p)["non_ceres_chain"]:
        price=D(table[project["material_family"]]["unit_sale_price"])
        for item in project["physical"]:
            if item["stage"]=="SOLD":
                assert D(item["revenue"])==D(item["quantity"])*price, (project["project_id"],item)
                count+=1
    return {"price_multiplier":ident["settings"]["price_multiplier"],"sale_count":count,"unit_sale_price":{k:v["unit_sale_price"] for k,v in table.items()}}
def compare(a,b,require_digest=False):
    exact=["body_year_status.csv","cash_blocks.json","checks.json","cumulative_by_year.csv",
        "deposit_events.json","deposits_yearly.csv","earmark_receipts.json","expansion_decisions.json",
        "inventory.csv","inventory.json","pooled_spending.json","selection_decisions.json",
        "settlement/body_year.csv","settlement/canon_body.csv","settlement/canon_system.csv",
        "settlement/yearly.csv","site_lifecycle.json","sponsor_limit_blocks.json","targets.csv"]
    diffs=[name for name in exact if (a/name).read_bytes()!=(b/name).read_bytes()]
    r1,r2=report(a),report(b)
    excluded={"runtime_seconds"}
    report_diff=sorted(k for k in set(r1)|set(r2) if k not in excluded and r1.get(k)!=r2.get(k))
    t1,t2=rows(a/"yearly.csv"),rows(b/"yearly.csv")
    shared=set(t1[0])&set(t2[0])-{"run","current_rss_kib","peak_rss_kib"}
    yearly_equal=[{k:r[k] for k in shared} for r in t1]==[{k:r[k] for k in shared} for r in t2]
    digests=None
    if require_digest:
        d1,d2=load(a/"ordered_kernel_digest.json"),load(b/"ordered_kernel_digest.json")
        digests={"identical":d1==d2,"uninterrupted":d1,"comparison":d2}
    return {"raw_files_compared":len(exact),"different_raw_files":diffs,"report_differences":report_diff,
            "yearly_equal":yearly_equal,"ordered_ledger_and_events":digests}
def main():
    result={}
    for loc,ref in [("control_a0/S0_A0","S0_A0"),("control_c/S0_C","S0_C"),("ret0/RET0","C_R1_K1")]:
        result[loc+"_step6"]=compare(OLD/ref,H/loc)
    result["resume"]=compare(H/"monolithic/MONOLITHIC",H/"resume_ret0/RET0",True)
    result["monolithic"]=compare(H/"ret0/RET0",H/"monolithic/MONOLITHIC")
    result["prices"]={name:actual_prices(H/name) for name in ["control_c/S0_C","price2/PRICE2","ret0/RET0","ret2/RET2","ret5/RET5","monolithic/MONOLITHIC","resume_ret0/RET0"]}
    one=result["prices"]["control_c/S0_C"]["unit_sale_price"]
    two=result["prices"]["price2/PRICE2"]["unit_sale_price"]
    mult=D(result["prices"]["price2/PRICE2"]["price_multiplier"])
    assert all(D(two[k])==D(v)*mult for k,v in one.items())
    (H/"exact_checks.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    for key,check in result.items():
        if key=="prices":continue
        assert not check["different_raw_files"] and not check["report_differences"] and check["yearly_equal"],(key,check)
        if check["ordered_ledger_and_events"] is not None:assert check["ordered_ledger_and_events"]["identical"]
if __name__=="__main__":main()
