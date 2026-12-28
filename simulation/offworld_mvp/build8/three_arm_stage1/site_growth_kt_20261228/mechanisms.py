"""Read final outputs to compare footprint, recurring charges and actual capacity additions."""
from audit_growth import H,cfg,G,load,write,show,F
from collections import Counter
import json
root=H/"runs"
cases=cfg["step6"]["runs"]
def series(d,name):
    return load(d,name+".json")
base=root/cases[0]["name"]
ref={x["body"] for x in series(base,"inventory")["assets"]}
construction=F(load(base,next(base.glob("*_report.json*")).name.removesuffix(".gz"))["scenario"]["project"]["physical_construction_cost"])
out=[]
for spec in cases:
    d=root/spec["name"]
    ident=series(d,"input_identity")
    assets={x["project_id"]:x for x in series(d,"inventory")["assets"]}
    here={x["body"] for x in assets.values()}
    charges=series(d,"maintenance") if spec["A"] else []
    rate=F(spec["maintenance_rate"])
    assert all(F(x["capital"])*rate==F(x["amount"]) and x["transaction"] for x in charges)
    if rate:
        assert len(charges)==sum(len(x["sale_years"]) for x in series(d,"site_lifecycle"))
    additions=series(d,"additions") if spec["C"] else []
    expanded=set()
    for x in additions:
        pid=x["project_id"]
        asset=assets[pid]
        assert (asset["body"],asset["owner"],asset["asset_id"])==(x["body"],x["owner"],x["asset"])
        template=ident["family_price_table"][asset["family_pursued"]]
        assert F(x["cost"])*F(template["productive_capacity"])==construction*F(G["capacity_step"])
        for debit in x["debits"]:
            source=assets[debit["source"]]
            assert (source["body"],source["owner"])==(x["body"],x["owner"])
            assert sum(F(z["amount"]) for z in debit["receipts"])==F(debit["amount"])
        expanded.add(pid)
    annual=load(d,"growth_yearly.csv")
    metrics=series(d,"growth_checks")
    decisions=series(d,"summary")["rejections"]
    counts={k:v for k,v in decisions.items() if k.startswith("rejected_")}
    top=max(counts,key=counts.get)
    out.append(dict(run=d.name,identity=ident["run_identity_sha256"],added_bodies="|".join(sorted(here-ref)),
        missing_bodies="|".join(sorted(ref-here)),maintenance_transfers=len(charges),
        maintenance_paid=show(sum((F(x["amount"]) for x in charges),F())),
        expanded_sites=len(expanded),capacity_paid=show(sum((F(x["cost"]) for x in additions),F())),
        unsold_sites=metrics["unsold_sites"],peak_resident_year=max(annual,key=lambda x:F(x["residents"]))["year"],
        peak_active=max(int(x["active"]) for x in annual),idle=annual[-1]["idle"],active=annual[-1]["active"],
        most_rejected=top if counts[top] else "",count=counts[top]))
    print(d.name,*list(out[-1].values())[2:])
write(H/"mechanisms.csv",out)
