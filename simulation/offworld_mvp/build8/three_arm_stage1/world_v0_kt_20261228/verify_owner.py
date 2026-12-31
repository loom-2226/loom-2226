"""Verify public owner-funding records; exact arithmetic, no replay."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict, Counter
import csv,json
H=Path(__file__).resolve().parent
cfg=json.loads((H/"local_demand_settings.json").read_text())
def js(p):return json.loads(p.read_text())
def rows(p):
    with p.open() as f:return list(csv.DictReader(f))
def total(xs):return sum(xs,F(0))
out={}
for spec in cfg["step6"]["runs"]:
    p=H/"runs"/spec["name"]
    if not (p/"summary.json").exists():continue
    inv=js(p/"inventory.json")
    assets={x["project_id"]:x for x in inv["assets"]}
    decisions=js(p/"owner_decisions.json");funds=js(p/"owner_funding.json")
    funded={x["candidate"]:x for x in decisions if x["result"]=="FUNDED"}
    assert len(funded)==sum(x["result"]=="FUNDED" for x in decisions)
    report=js(next(p.glob("*_report.json")))
    chains={x["project_id"]:x for x in report["non_ceres_chain"]}
    deposits={}
    for pid,c in chains.items():
        for x in c["physical"]:
            if x["stage"]=="DISTRIBUTED":
                for tid in x["txs"]:deposits[pid,tid]=F(x["reinvestment"])
    used=defaultdict(F);receipts=defaultdict(F);byyear=defaultdict(F)
    for x in funds:
        a,b=assets[x["source_project"]],assets[x["project_id"]]
        assert (a["owner"],a["body"])==(b["owner"],b["body"])==(x["owner"],x["body"])
        d=funded[x["project_id"]]
        assert x["decision_reference"]==d["decision_reference"] and x["year"]==d["year"]
        q=F(x["amount"]);assert q>0
        assert total(F(r["amount"]) for r in x["receipts"])==q
        for r in x["receipts"]:
            key=(x["source_project"],r["receipt"])
            receipts[key]+=F(r["amount"])
            assert receipts[key]<=deposits[key]
        used[x["project_id"]]+=q;byyear[x["year"]]+=q
    assert set(used)==set(funded)
    expansions={x["project_id"]:x for x in js(p/"expansion_decisions.json")}
    for pid,d in funded.items():
        x=expansions[pid]
        assert x["decision_reference"]==d["decision_reference"] and F(x["owner_reinvestment_spent"])==used[pid]
    for pid,d in funded.items():
        assert used[pid]==F(d["commitment"])<=F(d["share_available"])
        assert F(d["share_available"])==F(d["balance"])*F(spec["owner_reinvestment_share"])
        assert F(d["commitment"])<=F(d["usable"])
        if spec["max_payback_years"] is not None:assert F(d["payback_years"])<=F(spec["max_payback_years"])
    body=rows(p/"owner_body_conservation.csv")
    assert len(body)==cfg["coverage"]["bodies"]*(cfg["clock"]["end_year"]-cfg["clock"]["start_year"]+1)
    assert len({(x["body"],x["year"]) for x in body})==len(body)
    for x in body:assert F(x["inflow"])-F(x["outflow"])-F(x["closing"])+F(x["opening"])==F(x["residual"])==0
    annual=rows(p/"owner_yearly.csv");closing=F(0)
    for x in annual:
        assert F(x["residual"])==0 and F(x["owner_reinvestment_spent"])==byyear[int(x["year"])]
        closing+=F(x["reinvestment_received"])-F(x["scheduled_reinvestment_spent"])-F(x["owner_reinvestment_spent"])
        assert closing==F(x["stranded_balance"])
    assert bool(spec["owner_reinvestment_enabled"]) or not funds
    out[spec["name"]]=dict(body_years=len(body),residual="0",funded_projects=len(funded),funding_transfers=len(funds),missing_owner_decisions=0,receipt_scope_mismatches=0,annual_rows=len(annual),stranded_balance=str(closing),total_owner_spend=str(total(used.values())))
(H/"owner_checks.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
