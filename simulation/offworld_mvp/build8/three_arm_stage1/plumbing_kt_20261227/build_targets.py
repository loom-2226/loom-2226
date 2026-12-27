"""Project Step 2's retained records into five place targets; never re-simulate."""
import csv
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

from targets import (TARGETS, validate_view, derive, status_rows, staff_summary,
                     orbit_summary, PRESENT, NONE_HERE, NOT_MODELED)

HERE=Path(__file__).resolve().parent
STAGE=HERE.parent
ROOT=HERE.parents[4]
DB=ROOT/"data/LOOM_2226.sqlite3"
sys.dont_write_bytecode=True
def write_guard(event,args):
    if event=="open":
        path,_,flags=args
        if not isinstance(path,int) and flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):
            if Path(os.fsdecode(path)).resolve()!=Path(os.devnull) and not Path(os.fsdecode(path)).resolve().is_relative_to(HERE):
                raise RuntimeError("Write outside new place-target folder")
sys.addaudithook(write_guard)


def sha(raw):return hashlib.sha256(raw).hexdigest()
def digest(obj):return sha(json.dumps(obj,sort_keys=True,separators=(",",":")).encode())
def dump(name,data):(HERE/name).write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
def pinned(commit,path):
    return subprocess.check_output(["git","-C",str(ROOT),"show",f"{commit}:{path.relative_to(ROOT)}"])


def source_inputs(settings):
    inputs={}
    for name,relative in settings["inputs"].items():
        path=STAGE/relative
        # The retained VM report was deliberately not committed in Step 2.
        # All tracked inputs come directly from the pinned local Git object.
        inputs[name]=path.read_bytes() if name=="replay_report" else pinned(settings["source_commit"],path)
    return inputs


def reference_quote(body,start,report,portfolio,prices,rv,combined,settings):
    quote_year=int(portfolio["mission"]["quote_year"])
    rows=[r for r in prices["matrix"] if r["body"]==body and r["calendar_year"]==quote_year
          and r["mission_type"]==report["mission_type"] and r["status"]=="PRICED_TEST_ONLY"]
    assert len(rows)==1,body
    row=rows[0]
    quotes=[q for q in row["quotes"] if q["source"]==row["selected_source"] and
            q["price_fields"].get(row["selected_field"]) is not None]
    assert len(quotes)==1,body
    q=quotes[0]
    project=report["scenario"]["project"]
    assert D(start["total_capital_commitment"])==D(row["selected_model_units"])*D(start.get("mission_cost_share","1"))+D(project["physical_construction_cost"])+D(project["operating_float"]),body
    # Use only the exact held, actually selected price quote. Some sources
    # include flight days in the merged quote, others retain them in source CSV.
    days=q["method_fields"].get("flight_days")
    if days is None:
        matches=[r for r in rv if r["body"]==body and int(r["year"])==quote_year
                 and r["run_identity"]==q["run_identity"] and r["status"]=="PRICED_TEST_ONLY"
                 and row["selected_field"]=="total_usd" and D(r["total_usd"])==D(q["price_fields"]["total_usd"])]
        other=[r for r in combined if r["body"]==body and int(r["year"])==quote_year
               and r["run_identity"]==q["run_identity"] and r["status"]=="PRICED_TEST_ONLY"
               and r["mission_type_id"]==report["mission_type"]
               and r["vehicle_class_id"]==q["method_fields"].get("vehicle_class_id")
               and row["selected_field"]=="lowest_price_usd" and D(r["lowest_price_usd"])==D(q["price_fields"]["lowest_price_usd"])]
        assert len(matches)+len(other)<=1,body
        days=matches[0]["flight_days"] if matches else other[0]["best_flight_days"] if other else None
    if days is not None:days=str(days)
    marker=days in settings["flows"]["unavailable_reference_time_markers"]
    time_status=(days or "NOT_RETAINED") if marker or days is None else "RECORDED_OUTBOUND_REFERENCE"
    if marker:days=None
    return dict(reference_flight_days=days,reference_flight_days_status=time_status,reference_quote_source=row["selected_source"],
                reference_quote_year=quote_year,reference_direction=settings["flows"]["travel_direction"],
                shipment_travel_days=None)


def project_views(inventory,report,portfolio,prices,rv,combined,settings):
    assets={r["project_id"]:r for r in inventory["assets"]}
    starts={r["project_id"]:r for year in report["per_year"] for r in year["dominant_started"] or []}
    assert len(starts)==report["projects_started"]==len(assets) and set(starts)==set(assets)
    assert len({r["body"] for r in assets.values()})==len(assets),"Step 2 no longer one project per body"
    details={p["project_id"]:p for p in report["non_ceres_chain"]}
    assert len(details)==len(report["non_ceres_chain"]) and set(details)<=set(assets)
    omitted=set(assets)-set(details)
    known_counts=Counter(y for p in details.values() for y,_ in p["sales"])
    residual={r["year"]:r["sales"]-known_counts[r["year"]] for r in report["per_year"]}
    assert all(v>=0 for v in residual.values()) and sum(residual.values())==report["sales"]-sum(known_counts.values())
    if any(residual.values()):
        assert len(omitted)==1 and all(v in (0,1) for v in residual.values()),"Cannot identify omitted sale counts exactly"
    project=report["scenario"]["project"]
    families=report["scenario"]["material_families"]
    views=[]
    for pid,a in assets.items():
        family=a["family_pursued"]
        start=starts[pid]
        assert start["sponsor"]==a["sponsor"] and start["body"]==a["body"]
        assert a["decision_reference"] in inventory["start_decisions"]
        decision=inventory["start_decisions"][a["decision_reference"]]
        assert decision["project_id"]==pid and decision["sponsor"]==a["sponsor"]
        assert decision["year"]==start["year"]
        price_ref=reference_quote(a["body"],start,report,portfolio,prices,rv,combined,settings)
        p=details.get(pid)
        if p is not None:
            assert p["body"]==a["body"] and p["sponsor"]==a["sponsor"] and p["material_family"]==family
            assert p["owner"]==a["owner"] and p["owner_type"]==a["owner_type"]
            commissions=[x for x in p["physical"] if x["stage"]=="COMMISSIONED"]
            assert len(commissions)==1 and commissions[0]["year"]==a["year_commissioned"] and commissions[0]["asset"]==a["asset_id"]
            capacity=commissions[0]["capacity"]
            assert D(capacity)==D(families[family]["productive_capacity"])
            capacity_basis="Recorded commissioning capacity"
            sold={(x["year"],x["tx"]):x for x in p["physical"] if x["stage"]=="SOLD"}
            assert len(sold)==len(p["sales"]) and set(sold)=={tuple(x) for x in p["sales"]}
            sale_rows=[(y,tx,sold[(y,tx)].get("quantity"),"Recorded SOLD row") for y,tx in p["sales"]]
        else:
            # The omitted project is identified by exact accounting residual,
            # not a name, guessed schedule or fabricated sale quantity.
            capacity=families[family]["productive_capacity"]
            capacity_basis=settings["missing_data"]["omitted_project_capacity_basis"]
            sale_rows=[(y,None,None,"Exact annual sale-count residual; detailed sale absent") for y,n in residual.items() if n]
            assert len(omitted)==1
        sales=[dict(year=y,sale_transaction_ref=tx,quantity=quantity,
                    quantity_unit=project["resource_unit"],sale_record_basis=basis,
                    destination_market=project["buyer"]["account"],destination_location=None,
                    destination_recorded=False,**price_ref) for y,tx,quantity,basis in sale_rows]
        view=dict(body=a["body"],project_id=pid,decision_reference=a["decision_reference"],owner=a["owner"],
            owner_type=a["owner_type"],sponsor=a["sponsor"],family_pursued=family,
            capital_invested=start["total_capital_commitment"],capital_unit=project["currency"],capacity=capacity,capacity_basis=capacity_basis,
            commission_year=a["year_commissioned"],sales=sales)
        validate_view(view)
        views.append(view)
    assert sum(len(v["sales"]) for v in views)==report["sales"]
    return views


def write_csv(name,columns,rows):
    with (HERE/name).open("w",newline="") as f:
        w=csv.writer(f);w.writerow(columns);w.writerows(rows)


def main():
    raw_settings=(HERE/"settings.json").read_bytes()
    settings=json.loads(raw_settings)
    before=sha(DB.read_bytes())
    assert before==settings["expected_database_sha256"]
    print("DB_BEFORE",before,flush=True)
    raw=source_inputs(settings)
    data={name:json.loads(b) for name,b in raw.items() if not settings["inputs"][name].endswith(".csv")}
    inv,ck,source_id,r=(data[k] for k in ("inventory","checks","identity","replay_report"))
    assert r["world_id"]==inv["world_id"]==source_id["world_id"]==ck["world_id"]
    assert digest({k:v for k,v in source_id.items() if k!="run_identity_sha256"})==source_id["run_identity_sha256"]==ck["input_hash"]
    assert sha(raw["source_scenario"])==source_id["authored_scenario_sha256"]==r["source_authored_scenario_sha256"]
    assert sha(raw["merged_prices"])==r["price_table_sha256"]==source_id["price_table_sha256"]
    assert digest(r["scenario"])==r["scenario_sha256"]
    assert r["year_range"]==inv["year_range"] and set(r["sponsor_roster"])==set(inv["sponsor_catalog"])
    assert len(inv["body_catalog"])==ck["body_catalog_count"]==r["bodies"]
    assert len(inv["sponsor_catalog"])==ck["sponsor_catalog_count"]==r["campaign_sponsors"]
    assert [x["year"] for x in r["per_year"]]==list(range(inv["year_range"][0],inv["year_range"][1]+1))
    control=ck["control_hash"]
    assert control==data["baseline_control"]["route1_hash"]==data["original_control"]["control_sha256"]==settings["expected_control_sha256"]
    # No stable projected control payload was saved by the earlier replay.
    # Verify the original recorded digest against both pinned source reports;
    # hash those report bytes in identity. Do not run the control again.
    identity=dict(classification=settings["classification"],settings=settings,settings_sha256=sha(raw_settings),
        source_commit=settings["source_commit"],source_run_identity=source_id["run_identity_sha256"],
        source_sha256={name:sha(b) for name,b in raw.items()},world_id=inv["world_id"],
        world_scenario_id=inv["world_scenario_id"],control_sha256=control,
        control_verification="Recorded digest matched three pinned reports; not recomputed (no saved stable projection; no re-simulation)",
        database_sha256_before=before)
    identity["run_identity_sha256"]=digest(identity)
    print("RUN_IDENTITY",json.dumps(identity,sort_keys=True),flush=True)
    dump("input_identity.json",identity)
    rv=list(csv.DictReader(raw["rendezvous_v2_prices"].decode("utf-8-sig").splitlines()))
    combined=list(csv.DictReader(raw["combined_prices"].decode("utf-8-sig").splitlines()))
    assert set(settings["surface"]["kind_by_family"])==set(settings["orbital"]["kind_by_family"])==set(r["scenario"]["material_families"])
    assert set(settings["institutions"]["kind_by_owner_type"])==set(data["source_scenario"]["sponsor_owner_types"].values())
    views=project_views(inv,r,data["portfolio_scenario"],data["merged_prices"],rv,combined,settings)
    # Same strict schema used in the real path. Inject a forbidden extra field.
    validate_view(views[0])
    failures=0
    for bad in (dict(views[0],hidden_world_value="injected"),
                dict(views[0],sales=[dict(views[0]["sales"][0],hidden_truth="injected")])):
        try:validate_view(bad)
        except ValueError:failures+=1
        else:raise AssertionError("Hidden-field injection accepted")
    records,sites,unknown=derive(views,settings)
    assert len({x["record_id"] for x in records})==len(records)
    trace=[]
    for x in records:
        a=next((v for v in views if v["project_id"]==x["project_id"]),None)
        if a is None or a["decision_reference"]!=x["decision_reference"] or a["body"]!=x["body"]:
            trace.append(x["record_id"])
    assert not trace,trace
    columns,cells=status_rows(inv["body_catalog"],inv["year_range"],records,unknown,settings)
    expected=len(inv["body_catalog"])*r["year_count"]
    assert len(cells)==expected and len({(x[0],x[1]) for x in cells})==expected
    status_counts={k:dict(Counter(x[j] for x in cells)) for j,k in enumerate(columns) if j>=2}
    assert all(sum(c.values())==expected for c in status_counts.values())
    count_records=Counter(x["target"] for x in records)
    staff=D(settings["populations"]["staff_per_capacity"])
    staff_cases={"default":staff_summary(views,sites,settings["populations"],staff,inv["year_range"])}
    for name,multiplier in settings["populations"]["staff_test_multipliers"].items():
        staff_cases[name]=staff_summary(views,sites,settings["populations"],staff*D(multiplier),inv["year_range"])
    orbit_cases={"default":orbit_summary(views,settings["orbital"],D(settings["orbital"]["annual_shipment_threshold"]))}
    for name,threshold in settings["orbital"]["sensitivity_thresholds"].items():
        orbit_cases[name]=orbit_summary(views,settings["orbital"],D(threshold))
    assert count_records[TARGETS[0]]==count_records[TARGETS[3]]==len(inv["assets"])
    assert count_records[TARGETS[4]]==r["sales"]
    metadata=dict(classification=settings["classification"],world_id=inv["world_id"],year_range=inv["year_range"],
        body_catalog=inv["body_catalog"],sponsor_catalog=inv["sponsor_catalog"],
        run_identity_sha256=identity["run_identity_sha256"],settings_sha256=identity["settings_sha256"])
    dataset=dict(metadata,records=records,orbital_missing_amount_from_year=unknown,
        no_economic_feedback=True,destination_basis=settings["flows"]["destination_basis"])
    dump("targets.json",dataset)
    # Same 18,090 rows in CSV and JSON; one JSON line per cell is reviewable.
    with (HERE/"body_year_status.json").open("w") as f:
        f.write(json.dumps(dict(metadata,columns=columns))[:-1]+',"rows":[\n')
        f.write(",\n".join(json.dumps(x,separators=(",",":")) for x in cells))
        f.write("\n]}\n")
    write_csv("body_year_status.csv",columns,cells)
    fields=list(records[0])+sorted(set().union(*(set(x) for x in records))-set(records[0]))
    write_csv("targets.csv",fields,([x.get(k) for k in fields] for x in records))
    after=sha(DB.read_bytes())
    assert before==after
    # Re-read every source byte, including the untracked retained report.
    assert source_inputs(settings)==raw
    checks=dict(metadata,body_year_cells=expected,record_counts=dict(count_records),
        status_counts={k:{status:status_counts[k].get(status,0) for status in (PRESENT,NONE_HERE,NOT_MODELED)} for k in status_counts},
        missing_project_decision_traces=trace,hidden_field_clean_inputs_accepted=1,hidden_field_injections_rejected=failures,
        staff_sensitivity=staff_cases,orbital_sensitivity=orbit_cases,
        surface_size_counts=dict(Counter(x["size_class"] for x in sites)),
        operation_elapsed_years_counts=dict(Counter(x["operation_elapsed_years"] for x in sites)),
        operation_calendar_years_counts=dict(Counter(x["operation_calendar_years"] for x in sites)),
        sites_without_last_sale=[x["body"] for x in sites if x["operation_end_year"] is None],
        missing_sale_amounts=[{"body":v["body"],"year":s["year"]} for v in views for s in v["sales"] if s["quantity"] is None],
        missing_sale_transaction_refs=[{"body":v["body"],"year":s["year"]} for v in views for s in v["sales"] if s["sale_transaction_ref"] is None],
        missing_destination_location_count=sum(not s["destination_recorded"] for v in views for s in v["sales"]),
        destination_market_counts=dict(Counter(s["destination_market"] for v in views for s in v["sales"])),
        missing_shipment_travel_time_count=sum(s["shipment_travel_days"] is None for v in views for s in v["sales"]),
        missing_reference_flight_days=[{"body":v["body"],"year":s["year"]} for v in views for s in v["sales"] if s["reference_flight_days"] is None],
        orbital_unknown_from_year=unknown,control_sha256=control,control_verification=identity["control_verification"],
        database_sha256_before=before,database_sha256_after=after)
    dump("checks.json",checks)
    print("DB_AFTER",after,flush=True)
    print("RESULTS",json.dumps({k:v for k,v in checks.items() if k not in ("body_catalog","sponsor_catalog")},sort_keys=True),flush=True)


if __name__=="__main__":main()
