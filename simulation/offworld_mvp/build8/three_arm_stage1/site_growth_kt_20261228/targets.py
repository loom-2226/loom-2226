"""Thin derived place records. No simulation, economy or hidden-world access."""
from collections import Counter
from decimal import Decimal as D
import json
from pathlib import Path

TARGETS=("SURFACE_INFRASTRUCTURE","ORBITAL_INFRASTRUCTURE","POPULATIONS","INSTITUTIONS","FLOWS")
VIEW_FIELDS=frozenset(("body","project_id","decision_reference","owner","owner_type","sponsor",
    "family_pursued","capital_invested","capital_unit","capacity","capacity_basis","commission_year","sales"))
SALE_FIELDS=frozenset(("year","sale_transaction_ref","quantity","quantity_unit","sale_record_basis",
    "destination_market","destination_location","destination_recorded","reference_flight_days",
    "reference_quote_source","reference_quote_year","reference_direction","reference_flight_days_status","shipment_travel_days"))
PRESENT,NONE_HERE,NOT_MODELED="PRESENT","NONE_HERE","NOT_MODELED"


def validate_view(view):
    if set(view)!=VIEW_FIELDS:
        raise ValueError("sponsor view schema violation")
    for key in ("body","project_id","decision_reference","owner","owner_type","sponsor","family_pursued","capital_unit","capacity_basis"):
        if not isinstance(view[key],str) or not view[key]:
            raise ValueError("missing visible project provenance")
    for key in ("capital_invested","capacity"):
        val=D(view[key])
        if not val.is_finite() or val<=0:raise ValueError("invalid economic input")
    if type(view["commission_year"]) is not int or not isinstance(view["sales"],list):
        raise ValueError("invalid commission or sale collection")
    for sale in view["sales"]:
        if set(sale)!=SALE_FIELDS:
            raise ValueError("sponsor sale view schema violation")
        if type(sale["year"]) is not int or sale["year"]<view["commission_year"]:
            raise ValueError("sale before commissioning")
        if any(v is not None and type(v) not in (str,int,bool) for v in sale.values()):
            raise ValueError("non-scalar sponsor sale field")
        for key in ("quantity","reference_flight_days","shipment_travel_days"):
            if sale[key] is not None:
                val=D(sale[key])
                if not val.is_finite() or val<=0:raise ValueError("invalid recorded quantity/time")
        if sale["destination_recorded"] and sale["destination_location"] is None:
            raise ValueError("invalid recorded location")
    if len({x["year"] for x in view["sales"]})!=len(view["sales"]):
        raise ValueError("multiple sales in one project-year not represented by Step 2")


def record(view,target,kind,start,end,**details):
    return dict(record_id=f"{target}:{view['project_id']}:{kind}:{start}",target=target,
        kind=kind,body=view["body"],start_year=start,end_year=end,
        project_id=view["project_id"],decision_reference=view["decision_reference"],
        owner=view["owner"],owner_type=view["owner_type"],sponsor=view["sponsor"],
        family_pursued=view["family_pursued"],**details)


def surface(view,cfg):
    capital=D(view["capital_invested"])
    size=next(r["kind"] for r in cfg["size_classes"]
             if r["capital_upper_exclusive"] is None or capital<D(r["capital_upper_exclusive"]))
    start=view["commission_year"]
    last=max((s["year"] for s in view["sales"]),default=None)
    return record(view,TARGETS[0],cfg["kind_by_family"][view["family_pursued"]],start,None,
        size_class=size,capital_invested=view["capital_invested"],capital_unit=view["capital_unit"],capital_basis=cfg["capital_basis"],
        capacity=view["capacity"],capacity_basis=view["capacity_basis"],operation_start_year=start,
        operation_end_year=last,operation_elapsed_years=None if last is None else last-start,
        operation_calendar_years=None if last is None else last-start+1)


def orbital(view,cfg,threshold):
    # Step 2 has one commissioned project per body, and each sale represents
    # one project-year. Validate that fact before creating any node.
    earliest_unknown=None
    for sale in sorted(view["sales"],key=lambda s:s["year"]):
        amount=sale["quantity"]
        if amount is None:
            if earliest_unknown is None:earliest_unknown=sale["year"]
        elif D(amount)>threshold:
            if earliest_unknown is not None:
                # A crossing is certain here, but its first year is unknown.
                return None,earliest_unknown
            return record(view,TARGETS[1],cfg["kind_by_family"][view["family_pursued"]],
                sale["year"],None,threshold=str(threshold),qualifying_annual_quantity=amount,
                quantity_unit=sale["quantity_unit"],trigger_sale_transaction=sale["sale_transaction_ref"]),None
    return None,earliest_unknown


def population(view,site,cfg,staff):
    start,end=site["operation_start_year"],site["operation_end_year"]
    # No sale-year evidence means no supported operating-interval claim.
    if end is None:return []
    jobs=D(view["capacity"])*staff
    result=[record(view,TARGETS[2],"JOBS_AND_CREW",start,end,jobs=str(jobs),crew=str(jobs),
        capacity=view["capacity"],staff_per_capacity=str(staff))]
    first_resident=start+int(cfg["resident_consecutive_years"])-1
    if jobs>D(cfg["resident_jobs_threshold"]) and first_resident<=end:
        result.append(record(view,TARGETS[2],"RESIDENT_PRESENCE",first_resident,end,
            resident_presence=PRESENT,resident_headcount=None,
            resident_headcount_status=cfg["resident_headcount"],
            jobs_threshold=cfg["resident_jobs_threshold"],
            qualifying_consecutive_years=cfg["resident_consecutive_years"]))
    return result


def derive(views,settings):
    all_records=[]
    unknown={}
    sites=[]
    for view in views:
        validate_view(view)
        s=surface(view,settings["surface"]);sites.append(s);all_records.append(s)
        node,missing=orbital(view,settings["orbital"],D(settings["orbital"]["annual_shipment_threshold"]))
        if node:all_records.append(node)
        if missing is not None:unknown[view["body"]]=missing
        all_records.extend(population(view,s,settings["populations"],D(settings["populations"]["staff_per_capacity"])))
        all_records.append(record(view,TARGETS[3],settings["institutions"]["kind_by_owner_type"][view["owner_type"]],
            view["commission_year"],None,local_institutions_status=settings["institutions"]["local_institutions"]))
        for sale in view["sales"]:
            all_records.append(record(view,TARGETS[4],"SALE_SHIPMENT_COUNT",sale["year"],sale["year"],
                **sale,what=view["family_pursued"],shipment_count=1,ships_status=settings["flows"]["ships"]))
    if len({v["body"] for v in views}) != len(views):
        # Aggregate same-family shipments (different quantity units are not added).
        groups={}
        for v in views:groups.setdefault((v["body"],v["family_pursued"]),[]).append(v)
        all_records=[r for r in all_records if r["target"]!=TARGETS[1] and r["kind"]!="RESIDENT_PRESENCE"]
        unknown={}
        for (b,f),group in groups.items():
            sales={}
            for v in group:
                for sale in v["sales"]:sales.setdefault(sale["year"],[]).append((v,sale))
            for y,parts in sorted(sales.items()):
                if any(s["quantity"] is None for _,s in parts):
                    unknown[b]=min(y,unknown.get(b,y));break
                total=sum((D(s["quantity"]) for _,s in parts),D(0))
                if total>D(settings["orbital"]["annual_shipment_threshold"]):
                    v,s=parts[0];node=record(v,TARGETS[1],settings["orbital"]["kind_by_family"][f],y,None,
                        threshold=settings["orbital"]["annual_shipment_threshold"],qualifying_annual_quantity=str(total),
                        quantity_unit=s["quantity_unit"],trigger_sale_transaction=s["sale_transaction_ref"],
                        contributing_projects=[v["project_id"] for v,s in parts],contributing_decisions=[v["decision_reference"] for v,s in parts],
                        contributing_sales=[s["sale_transaction_ref"] for v,s in parts])
                    all_records.append(node);break
        jobs={}
        for r in all_records:
            if r["kind"]=="JOBS_AND_CREW":jobs.setdefault(r["body"],[]).append(r)
        cfg=settings["populations"]
        for b,js in jobs.items():
            first=min(j["start_year"] for j in js);last=max(j["end_year"] for j in js)
            consecutive=0;start=None
            for y in range(first,last+2):
                now=[j for j in js if active(j,y)]
                if sum((D(j["jobs"]) for j in now),D(0))>D(cfg["resident_jobs_threshold"]):
                    consecutive+=1
                    if consecutive==int(cfg["resident_consecutive_years"]):start=y;anchor=now[0]
                else:
                    if start is not None:
                        v=next(v for v in views if v["project_id"]==anchor["project_id"])
                        all_records.append(record(v,TARGETS[2],"RESIDENT_PRESENCE",start,y-1,
                            resident_presence=PRESENT,resident_headcount=None,resident_headcount_status=cfg["resident_headcount"],
                            jobs_threshold=cfg["resident_jobs_threshold"],qualifying_consecutive_years=cfg["resident_consecutive_years"]))
                        start=None
                    consecutive=0
    return all_records,sites,unknown


def active(r,year):
    return r["start_year"]<=year and (r["end_year"] is None or year<=r["end_year"])


def status_rows(catalog,year_range,records,unknown,settings):
    by_body={b:[] for b in catalog}
    for r in records:by_body[r["body"]].append(r)
    columns=["body","year",*TARGETS,"RESIDENT_PRESENCE","RESIDENT_HEADCOUNT","LOCAL_INSTITUTIONS","SHIPS"]
    rows=[]
    for body in catalog:
        for year in range(year_range[0],year_range[1]+1):
            current=[r for r in by_body[body] if active(r,year)]
            statuses=[PRESENT if any(r["target"]==t for r in current) else
                settings["missing_data"]["orbital_status"] if t==TARGETS[1] and body in unknown and year>=unknown[body]
                else NONE_HERE for t in TARGETS]
            resident=PRESENT if any(r["kind"]=="RESIDENT_PRESENCE" for r in current) else NONE_HERE
            rows.append([body,year,*statuses,resident,settings["populations"]["resident_headcount"],
                         settings["institutions"]["local_institutions"],settings["flows"]["ships"]])
    return columns,rows


def lookup(dataset,status_table,body,year):
    body=body.upper()
    if body not in dataset["body_catalog"] or not dataset["year_range"][0]<=year<=dataset["year_range"][1]:
        raise ValueError("body or year outside the replay catalog/clock")
    first,last=dataset["year_range"]
    index=dataset["body_catalog"].index(body)*(last-first+1)+year-first
    cell=status_table["rows"][index]
    assert cell[:2]==[body,year]
    statuses=dict(zip(status_table["columns"],cell))
    matched=[r for r in dataset["records"] if r["body"]==body and active(r,year)]
    return {"body":body,"year":year,"world_id":dataset["world_id"],"targets":{
        t:{"status":statuses[t],"records":[r for r in matched if r["target"]==t],
            **({"reason":"Sale amount not retained; first threshold crossing cannot be evaluated"} if
                t==TARGETS[1] and statuses[t]==NOT_MODELED else {})}
        for t in TARGETS},"subtarget_statuses":{k:statuses[k] for k in status_table["columns"][2+len(TARGETS):]}}


def staff_summary(views,sites,cfg,staff,year_range):
    records=[r for v,s in zip(views,sites) for r in population(v,s,cfg,staff)]
    crew=[r for r in records if r["kind"]=="JOBS_AND_CREW"]
    residents=[r for r in records if r["kind"]=="RESIDENT_PRESENCE"]
    crew_by_year={y:sum((D(r["crew"]) for r in crew if active(r,y)),D(0))
                  for y in range(year_range[0],year_range[1]+1)}
    peak=max(crew_by_year.values())
    return dict(staff_per_capacity=str(staff),job_slots_across_sites=str(sum((D(r["jobs"]) for r in crew),D(0))),
        peak_simultaneous_crew=str(peak),peak_years=[y for y,v in crew_by_year.items() if v==peak],
        crew_person_years=str(sum(crew_by_year.values(),D(0))),resident_sites=len(residents),
        resident_site_years=sum(r["end_year"]-r["start_year"]+1 for r in residents))


def orbit_summary(views,cfg,threshold):
    nodes=[];unknown=[]
    for v in views:
        node,missing=orbital(v,cfg,threshold)
        if node:nodes.append(node)
        if missing is not None:unknown.append(v["body"])
    return dict(threshold=str(threshold),nodes=len(nodes),
        start_year_counts=dict(sorted(Counter(r["start_year"] for r in nodes).items())),
        unknown_bodies=sorted(unknown))


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description="Read all five derived place targets at a body and year.")
    p.add_argument("body");p.add_argument("year",type=int)
    args=p.parse_args()
    here=Path(__file__).resolve().parent
    print(json.dumps(lookup(json.loads((here/"targets.json").read_text()),
        json.loads((here/"body_year_status.json").read_text()),args.body,args.year),indent=2))
