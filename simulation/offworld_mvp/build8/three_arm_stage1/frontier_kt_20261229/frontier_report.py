"""Independent public-output checks and chart tables for the frontier experiment."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
import csv,json,gzip,hashlib,sys
H=Path(__file__).resolve().parent
cfg=json.loads((H/"local_demand_settings.json").read_bytes())
rules=cfg["frontier"]
ladder=json.loads((H/"region_ladder.json").read_bytes())
def load(d,name):
    p=d/name
    raw=p.read_bytes() if p.exists() else gzip.decompress((d/(name+".gz")).read_bytes())
    return list(csv.DictReader(raw.decode().splitlines())) if name.endswith(".csv") else json.loads(raw)
def write(path,rows):
    if not rows:return
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def value(x):
    with localcontext() as c:
        c.prec=20
        return str(D(x.numerator)/D(x.denominator))
annual=[];summary=[];empty=[];nodes=[];depot=[];holds=[];discounts=[]
comparisons={}
control_shortfall_residuals=[]
hold_targets=[]
for spec in cfg["step6"]["runs"]:
    name=spec["name"];d=H/"runs"/name
    if spec["market_reference"]:
        comparisons[name]=load(d,"exact_control.json")
        assert all(comparisons[name].values())
    inv=load(d,"inventory.json")
    report=load(d,next(d.glob("*_report.json*")).name.removesuffix(".gz"))
    years=range(*[inv["year_range"][0],inv["year_range"][1]+1])
    logs=load(d,"frontier_sponsor_year.csv")
    assert len(logs)==len(years)*len(inv["sponsor_catalog"])==len({(int(x["year"]),x["sponsor"]) for x in logs})
    assert {x["sponsor"] for x in logs}==set(inv["sponsor_catalog"])
    h_count=Counter();sums=defaultdict(F);ends=Counter();expiries=Counter();target_counts=Counter();target_shortfall=defaultdict(F);target_peak=defaultdict(F)
    for x in logs:
        y=int(x["year"]);h=x["hold"]=="True"
        if x["target"]:
            assert x["candidate"] and x["study_reference"]
            exact=max(F(),F(x["commitment"])-F(x["funds"]))
            residual=F(x["shortfall"])-exact
            if residual:
                assert spec["control_compare"] and not spec["frontier_S"]
                control_shortfall_residuals.append(dict(run=name,year=y,sponsor=x["sponsor"],candidate=x["candidate"],
                  recorded=x["shortfall"],exact=str(exact),residual=str(residual)))
        else:assert not h
        if h:
            assert spec["frontier_S"] and F(x["shortfall"])>0 and 0<int(x["years_held"])<=rules["S_years"]
            h_count[y]+=1;sums[y]+=F(x["shortfall"]);ends[x["sponsor"]]+=1
            target_counts[x["target"]]+=1;target_shortfall[x["target"]]+=F(x["shortfall"]);target_peak[x["target"]]=max(target_peak[x["target"]],F(x["shortfall"]))
        if x["outcome"]=="RELEASED":expiries[y]+=1
    for body,n in sorted(target_counts.items()):
        hold_targets.append(dict(run=name,body=body,hold_years=n,cumulative_shortfall=value(target_shortfall[body]),cumulative_shortfall_exact=str(target_shortfall[body]),peak_shortfall=value(target_peak[body]),peak_shortfall_exact=str(target_peak[body])))
    dep=load(d,"frontier_depots.json")
    nd=load(d,"frontier_nodes.json")
    ds=load(d,"frontier_discounts.json")
    start=load(d,"start_references.json")
    starts={x["project_id"]:x for x in start}
    assert all(x["decision_reference"] for x in start)
    byyear={(x["year"],x["rung"]):x for x in dep}
    assert len(byyear)==len(dep)
    for x in nd:
        assert all(p in starts for p in x["projects"])
        assert all(x["decisions"]) and F(x["quantity"])>F(load(H,"place_settings.json")["orbital"]["annual_shipment_threshold"])
    for x in ds:
        assert spec["frontier_D"]
        assert x["destination_rung"]==x["source_rung"]+1 and (x["year"]-1,x["source_rung"]) in byyear
        assert ladder["body_rung"][x["body"]]==x["destination_rung"]
        assert x["study_reference"] and F(x["discounted_mission"])==F(x["original_mission"])*(1-F(rules["D_share"]))
    for x in dep:assert all(p in starts for p in x["projects"])
    # Independently reconstruct the qualifying nodes and actual operations
    # from the public physical history, not from frontier state.
    shipped=defaultdict(F);operated=defaultdict(list)
    for chain in report["non_ceres_chain"]:
        if chain["material_family"]!=rules["depot_family"]:continue
        b=chain["body"]
        for e in chain["physical"]:
            if e["stage"]=="SOLD":shipped[e["year"],b]+=F(e["quantity"])
            elif e["stage"]=="EXTRACTED" and F(e["actual"])>0:
                operated[e["year"]].append((b,chain["project_id"]))
    threshold=F(load(H,"place_settings.json")["orbital"]["annual_shipment_threshold"])
    node_year={}
    for (y,b),q in sorted(shipped.items()):
        if q>threshold:node_year.setdefault(b,y)
    assert {x["body"]:x["year"] for x in nd}==node_year
    reconstruct=defaultdict(set)
    for y,sites in operated.items():
        for b,p in sites:
            if b in node_year and node_year[b]<=y:reconstruct[y,ladder["body_rung"][b]].add(p)
    assert {(x["year"],x["rung"]):set(x["projects"]) for x in dep}==dict(reconstruct)

    for x in nd:nodes.append(dict(run=name,**x))
    for x in dep:depot.append(dict(run=name,**x))
    for x in ds:discounts.append(dict(run=name,**x,started_same_year=x["candidate"] in starts and starts[x["candidate"]]["year"]==x["year"]))
    # S suppresses the entire project-selection group, including additions.
    held={(int(x["year"]),x["sponsor"]) for x in logs if x["hold"]=="True"}
    assert all((x["year"],x["sponsor"]) not in held for x in start)
    for y in years:
        holds.append(dict(run=name,year=y,holding_sponsors=h_count[y],shortfall=value(sums[y]),shortfall_exact=str(sums[y]),released_sponsors=expiries[y]))
    if not spec["shared_demand"]:continue
    gy=load(d,"growth_yearly.csv"); market=load(d,"market_yearly.csv")
    ident=load(d,"input_identity.json")
    price={f:F(x["unit_sale_price"]) for f,x in ident["family_price_table"].items()}
    ratio=defaultdict(F)
    for row in market:
        y=int(row["year"]); ratio[y]=max(ratio[y],F(row["price"])/price[row["family"]])
    for x in gy:
        y=int(x["year"])
        annual.append(dict(run=name,year=y,bodies_with_anything=x["bodies_with_anything"],residents=x["residents"],
                           max_price_ratio=value(ratio[y]),max_price_ratio_exact=str(ratio[y]),cash_blocked_sites=x["blocked"],
                           holds=h_count[y],hold_shortfall=value(sums[y]),hold_shortfall_exact=str(sums[y])))
    life=load(d,"site_lifecycle.json")
    local=load(d,"local_capacity_projects.json")
    present={x["body"] for x in life if x["commission_year"] is not None}|{x["body"] for x in local if x.get("installed_year") is not None}
    studies=defaultdict(list)
    for x in report["study_family_findings"]:studies[x["body"]].append(x)
    unpriced={x["body"] for x in report["unpriced"]}
    pending=defaultdict(list)
    for x in logs:
        if x["target"]:pending[x["target"]].append(x)
    for b in sorted(set(inv["body_catalog"])-present):
        found=studies[b];pos=[x for x in found if x["review_result"]=="SUPPORTS_ADVANCE"]
        targets=pending[b]
        if b in unpriced:reason="NO_SUPPORTED_MISSION_QUOTE"
        elif pos and not any(x["families_found"] for x in pos):reason="NO_FAMILY_FOUND"
        elif not found:reason="NO_STUDY_FINDING"
        elif not pos:reason="NO_POSITIVE_STUDY"
        elif any(x["body"]==b for x in life):reason="STARTED_NOT_COMMISSIONED"
        elif targets and all(F(x["shortfall"])>0 for x in targets):reason="TARGET_OBSERVED_UNAFFORDABLE"
        elif not targets:reason="POSITIVE_NEVER_CHEAPEST_EMPTY_TARGET"
        else:reason="OBSERVED_AFFORDABLE_TARGET_NOT_STARTED"
        empty.append(dict(run=name,body=b,reason=reason,positive_studies=len(pos),
                          sponsors=";".join(sorted({x["sponsor"] for x in found})),
                          families_found=";".join(sorted({f for x in pos for f in x["families_found"]})),
                          years_targeted=len(targets),years_held=sum(x["hold"]=="True" for x in targets),
                          years_target_affordable=sum(F(x["shortfall"])==0 for x in targets)))
    assert len(present)==int(gy[-1]["bodies_with_anything"])
    summary.append(dict(run=name,bodies=len(present),residents=gy[-1]["residents"],
                        peak_price_ratio=value(max(ratio.values())),peak_price_ratio_exact=str(max(ratio.values())),
                        holds=sum(h_count.values()),released_sponsor_years=sum(expiries.values()),
                        cumulative_hold_shortfall=str(sum(sums.values(),F())),peak_annual_hold_shortfall=str(max(sums.values(),default=F())),
                        discount_quotes=len(ds),discounted_starts=sum(x["candidate"] in starts and starts[x["candidate"]]["year"]==x["year"] for x in ds),
                        depot_rung_years=len(dep),depot_nodes=len(nd),cash_blocked_site_years=sum(int(x["blocked"]) for x in gy),
                        peak_rss_kib=load(d,"summary.json")["peak_rss_kib"]))
write(H/"frontier_yearly.csv",annual)
write(H/"frontier_summary.csv",summary)
write(H/"empty_bodies.csv",empty)
write(H/"depot_nodes.csv",nodes)
write(H/"depot_years.csv",depot)
write(H/"hold_yearly.csv",holds)
write(H/"hold_targets.csv",hold_targets)
write(H/"discounts.csv",discounts)
write(H/"control_logging_residuals.csv",control_shortfall_residuals)
(H/"frontier_checks.json").write_text(json.dumps({"exact_comparisons":comparisons,"sponsor_year_rows":len(holds)*len(cfg["sponsor_owner_types"]),"discount_checks":len(discounts),"depot_rung_year_checks":len(depot),"node_checks":len(nodes),"missing_frontier_references":0,"control_shortfall_nonzero":dict(Counter(x["run"] for x in control_shortfall_residuals))},indent=2)+"\n")
print(json.dumps(summary,indent=2))
