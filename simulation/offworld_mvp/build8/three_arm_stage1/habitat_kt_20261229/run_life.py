"""Six authored lifetime/reserve replays. The inherited check is unchanged."""
import csv, json, io
from collections import Counter
from copy import deepcopy
from decimal import Decimal as D
from pathlib import Path
import run_case as r
import run_multi_project as m
import run_sweep as s
from inventory import project_inventory, write_exports
from study import select_family
from targets import TARGETS, validate_view, derive, status_rows, active, staff_summary
from build_targets import reference_quote, source_inputs

HERE=r.HERE
CONFIG=r.CONFIG
STAGE=HERE.parent
OLD=STAGE/"places_kt_20261227"
OLD_REPORT=OLD/"replay_artifacts"/(r.old_identity["cases"][0]["name"]+"_report.json")
PLACE=json.loads((HERE/"place_settings.json").read_text())
AUTH_HASH=r.sha((HERE/"scenario.json").read_bytes())
PLACE_HASH=r.sha((HERE/"place_settings.json").read_bytes())

def dump(path,obj):
    with path.open("w") as f:
        from history import History
        json.dump(obj,f,default=lambda x:list(x) if isinstance(x,History) else m.jsonable(x),sort_keys=True,indent=2)
        f.write("\n")

def write_csv(path,columns,rows):
    with path.open("w",newline="") as f:
        w=csv.writer(f);w.writerow(columns);w.writerows(rows)

def effective_families(case):
    families=deepcopy(CONFIG["material_families"])
    if case["reserve_extractions"] is not None:
        count=D(case["reserve_extractions"])
        for family in families.values():
            amount=D(family["quantity_per_operation"])*count
            delta=amount-D(family["recoverable"])
            for key in ("recoverable","accessible","in_situ"):
                family[key]=str(D(family[key])+delta)
    return families

class LifeCampaign(r.RefillCampaign):
    def _definition(self,*args):
        d=super()._definition(*args)
        offsets=d["schedule_offsets"]
        commission=offsets["construction_year_2"]
        for key in list(offsets):
            if key.startswith("operation_year_"): del offsets[key]
        if getattr(self,"spec",{}).get("A"):
            # Only financing milestones are dated. No schedule controls extraction.
            offsets["operation_year_2"]=commission+2
            offsets["operation_year_3"]=commission+3
            offsets["operation_year_4"]=commission+4
            offsets.pop("appropriation_year_2",None)
            return d
        for i in range(1,self.sale_cap+1):
            offsets["operation_year_"+str(i)]=commission+i
        offsets["appropriation_year_2"]=commission+self.sale_cap+1
        return d

def derive_places(directory,inv,report,portfolio,prices,rv,combined,campaign,kernel,identity):
    starts={x["project_id"]:x for x in campaign.started}
    projects={p.project:p for p in campaign.project_states.values()}
    views=[]
    expansion_ids={x["project_id"] for x in getattr(campaign,"expansions",[])}
    for a in inv["assets"]:
        pid=a["project_id"]; p=projects[pid]; start=starts[pid]
        quote=reference_quote(a["body"],dict(start,mission_cost_share=str(campaign.cost_share) if pid in expansion_ids else "1"),report,portfolio,prices,rv,combined,PLACE)
        sale_rows=[dict(year=int(x["year"]),sale_transaction_ref=x["tx"],quantity=x["quantity"],
            quantity_unit=p.definition["resource_unit"],sale_record_basis="Recorded SOLD row",
            destination_market=report["scenario"]["project"]["buyer"]["account"],destination_location=None,
            destination_recorded=False,**quote) for x in p.physical if x["stage"]=="SOLD"]
        v=dict(body=a["body"],project_id=pid,decision_reference=a["decision_reference"],owner=a["owner"],
            owner_type=a["owner_type"],sponsor=a["sponsor"],family_pursued=a["family_pursued"],
            capital_invested=start["total_capital_commitment"],capital_unit=p.definition["currency"],
            capacity=str(kernel.state.assets[a["asset_id"]].capacity),capacity_basis="Recorded commissioning capacity",
            commission_year=a["year_commissioned"],sales=sale_rows)
        validate_view(v);views.append(v)
    assert sum(len(v["sales"]) for v in views)==report["sales"]
    # No new modeled targets or new role for place records in the economy.

    records,sites,unknown=derive(views,PLACE)
    cols,rows=status_rows(inv["body_catalog"],inv["year_range"],records,unknown,PLACE)
    statuses={t:dict(Counter(row[cols.index(t)] for row in rows)) for t in cols[2:]}
    for counts in statuses.values():
        for key in ("PRESENT","NONE_HERE","NOT_MODELED"): counts.setdefault(key,0)
        assert sum(counts.values())==len(inv["body_catalog"])*(inv["year_range"][1]-inv["year_range"][0]+1)
    assert all(x["decision_reference"] in inv["start_decisions"] for x in records)
    clean=deepcopy(views[0]);validate_view(clean);injections=0
    for nested in (False,True):
        tampered=deepcopy(clean)
        target=tampered["sales"][0] if nested else tampered
        target["hidden_world_field"]="INJECTED"
        try:validate_view(tampered)
        except ValueError:injections+=1
        else:raise AssertionError("hidden field escaped")
    family_view=campaign.family_studies[0]
    clean_study={k:family_view[k] for k in ("body","sponsor","year","study_receipt","observation_id","families_found")}
    select_family(clean_study,CONFIG["material_families"])
    try:select_family(dict(clean_study,hidden_world_field="INJECTED"),CONFIG["material_families"])
    except ValueError:injections+=1
    else:raise AssertionError("study hidden field escaped")
    meta=dict(classification=PLACE["classification"],world_id=inv["world_id"],year_range=inv["year_range"],
          body_catalog=inv["body_catalog"],sponsor_catalog=inv["sponsor_catalog"],
          run_identity_sha256=identity["run_identity_sha256"],settings_sha256=PLACE_HASH)
    dump(directory/"targets.json",dict(meta,records=records,no_economic_feedback=True,orbital_missing_amount_from_year=unknown))
    dump(directory/"body_year_status.json",dict(meta,columns=cols,rows=rows))
    write_csv(directory/"body_year_status.csv",cols,rows)
    fields=sorted({k for x in records for k in x})
    write_csv(directory/"targets.csv",fields,([x.get(k) for k in fields] for x in records))
    crew_records=[x for x in records if x["kind"]=="JOBS_AND_CREW"]
    end=inv["year_range"][1]
    summary=staff_summary(views,sites,PLACE["populations"],D(PLACE["populations"]["staff_per_capacity"]),inv["year_range"])
    summary["crew_at_end"]=str(sum((D(x["crew"]) for x in crew_records if active(x,end)),D(0)))
    return dict(status_counts=statuses,record_counts=dict(Counter(x["target"] for x in records)),
        hidden_clean_views=2,hidden_injections_rejected=injections,crew=summary,
        missing_reference_time_bodies=sorted({v["body"] for v in views if any(x["reference_flight_days"] is None for x in v["sales"])}),
        untraced_records=[])

def life_rows(campaign,kernel,inv):
    assets={a["project_id"]:a for a in inv["assets"]}
    start={x["project_id"]:x for x in campaign.started}
    blocks={x["project_id"] for x in campaign.cash_blocks if x["profitable"]}
    results=[]
    end=inv["year_range"][1]
    for p in campaign.project_states.values():
        a=assets.get(p.project)
        resource=kernel.resources[p.resource]
        rem=resource.remaining
        extracts=[x for x in p.physical if x["stage"]=="EXTRACTED"]
        initial=p.family_value("recoverable")
        used=sum((D(x["actual"]) for x in extracts),D(0))
        if a and not getattr(campaign,"enabled",False):assert initial-used==D(rem)
        results.append(dict(body=p.body,sponsor=p.sponsor,project_id=p.project,owner_type=p.owner_destination["owner_type"],
            family=p.definition["material_family"],start_year=start[p.project]["year"],
            commission_year=None if a is None else a["year_commissioned"],decision_reference=None if a is None else a["decision_reference"],
            scheduled_last_year=None if campaign.spec["A"] else p.offset_year("operation_year_"+str(campaign.sale_cap)),
            sale_years=sorted(p.sales),extraction_count=len(extracts),quantity_extracted=str(used),
            authored_recoverable=str(initial),remaining_authored_reserve=None if rem is None else str(rem),
            equivalent_extractions_used=str(used/D(campaign.book.table[p.definition["material_family"]]["quantity_per_operation"])),
            exhausted=bool(a and D(rem)==0),kernel_status=kernel.state.projects[p.project].status,
            operating_in_final_year=end in p.sales or bool(a and a["year_commissioned"]==end),
            profitable_cash_blocked=p.project in blocks,
            last_sale_year=max(p.sales,default=None)))
    return results

def compare_old(report,inv,life,old_report,old_inv):
    old_details={x["project_id"]:x for x in old_report["non_ceres_chain"]}
    new_details={x["project_id"]:x for x in m.jsonable(report["non_ceres_chain"])}
    names={x["project_id"]:x["body"] for x in inv["assets"]+old_inv["assets"]}
    detail_differences=[names.get(pid,pid) for pid,d in old_details.items() if new_details.get(pid)!=d]
    before={x["project_id"]:x for x in old_inv["assets"]};after={x["project_id"]:x for x in inv["assets"]}
    commissioning_differences=[names.get(pid,pid) for pid in sorted(set(before)|set(after)) if before.get(pid)!=after.get(pid)]
    keys=("projects_started","distinct_started_bodies","distinct_started_sponsors","sales","money_returned","kernel_transactions",
        "per_year","annual_diagnostics","candidate_dispositions","annual_funding_transactions")
    report_differences=[k for k in keys if m.jsonable(report[k])!=old_report[k]]
    exhaustion_diffs=[]
    for x in life:
        chain=old_details.get(x["project_id"])
        if chain is not None:
            last=[r for r in chain["physical"] if r["stage"]=="EXTRACTED"]
            if not last or D(last[-1]["remaining"])!=D(x["remaining_authored_reserve"]):
                exhaustion_diffs.append(x["body"])
    # The retained baseline intentionally omitted one detailed chain; verify its
    # number of sales through exact annual aggregate residuals.
    omitted=set(before)-set(old_details)
    residual_checks=[]
    for pid in omitted:
        old_counts=Counter(y for p in old_details.values() for y,_ in p["sales"])
        residual=[y["year"] for y in old_report["per_year"] if y["sales"]-old_counts[y["year"]]==1]
        current=next(x for x in life if x["project_id"]==pid)
        assert current["sale_years"]==residual
        family=CONFIG["material_families"][current["family"]]
        assert D(current["remaining_authored_reserve"])==D(family["recoverable"])-D(family["quantity_per_operation"])*len(residual)
        residual_checks.append(current["body"])
    return dict(commissioning_differences=commissioning_differences,retained_project_differences=detail_differences,
                economic_report_differences=report_differences,exhaustion_differences=exhaustion_diffs,
                omitted_baseline_chain_verified_from_exact_annual_residual=residual_checks,
                omitted_baseline_detailed_events_not_retained=sorted(residual_checks))

def main():
    before=r.sha(r.DB.read_bytes())
    assert before==r.old_identity["world_db_before_sha256"]
    print("DB_BEFORE",before,flush=True)
    cfg=CONFIG
    old_report=json.loads(OLD_REPORT.read_text())
    old_inv=json.loads(r.git("show","d4faefe:"+str((OLD/"inventory.json").relative_to(r.ROOT))))
    old_checks=json.loads(r.git("show","d4faefe:"+str((OLD/"checks.json").relative_to(r.ROOT))))
    old_starts={a["body"] for a in old_inv["assets"]}
    affordability={"DEFERRED_INSUFFICIENT_SPONSOR_CAPITAL","DEFERRED_NO_AFFORDABLE_ELIGIBLE_PROJECT"}
    poor={q["body"] for q in old_report["candidate_dispositions"] if q.get("outcome") in affordability and "body" in q}
    for q in old_report["candidate_dispositions"]:
        if q.get("outcome") in affordability:poor.update(q.get("eligible_candidates",[]))
    source=source_inputs(PLACE)
    rv=list(csv.DictReader(io.StringIO(source["rendezvous_v2_prices"].decode("utf-8-sig"))))
    combined=list(csv.DictReader(io.StringIO(source["combined_prices"].decode("utf-8-sig"))))
    r.m.WORLD=r.StudyWorld(cfg,r.ALL_BODIES)
    try:
        m.write=s.write
        m._total_money=s._conservation_total
        base,scenario_bytes,_,prices,_=m.load_inputs()
        price_path=r.BASE/cfg["merged_price_file"];r.check(price_path)
        price_bytes=price_path.read_bytes()
        assert r.sha(price_bytes)==r.old_identity["price_table_sha256"]
        audit=json.loads(price_bytes)
        portfolio=json.loads((HERE/"scenario_portfolio.json").read_text())
        control=r.replay(r.AllBodyCampaign(body_count=len(r.ALL_BODIES),ceilings_enabled=True))
        assert control==r.old_summary["route1_hash"]==m.EXPECTED_ROUTE1
        print("CONTROL_HASH",control,flush=True)
        s.OUT=r.SCRATCH
        parity=m.ceres_equivalence(base,prices)
        print("EQUIVALENCE",json.dumps(parity),flush=True)
        firewall=r.tripwire_check();assert firewall["deliberate_hidden_field"]=="REJECTED"
        original_case=s.case_scenario
        results=[]
        for spec in cfg["site_life_runs"]:
            name=spec["name"];directory=HERE/name;directory.mkdir(exist_ok=True)
            print("START",name,json.dumps(spec),flush=True)
            families=effective_families(spec)
            case=deepcopy(r.old_identity["cases"][0])
            def effective_case(authored,case):
                d=original_case(authored,case)
                d["sponsor_refill_sweep"]={"treasury_return_appropriation_share":case["refill_share"],
                    "sale_cap":spec["site_lifetime_years"]-1,"price_multiplier":case["price_multiplier"],
                    "authored_scenario_sha256":AUTH_HASH,"classification":"TEST_ONLY_NONCANON"}
                d["material_families"]=deepcopy(families)
                d["world_id"]=cfg["world_id"]
                d["site_life"]=spec
                return d
            s.case_scenario=effective_case;s.FundedCampaign=LifeCampaign
            s.OUT=r.SCRATCH/name;s.OUT.mkdir(exist_ok=True)
            identity=dict(source_step2_commit="d4faefe",authored_scenario_sha256=AUTH_HASH,
                place_settings_sha256=PLACE_HASH,site_life=spec,reserve_table=families,
                price_table_sha256=r.sha(price_bytes),base_scenario_sha256=r.sha(scenario_bytes),
                baseline_input_hash=old_checks["input_hash"],database_sha256_before=before,
                control_hash=control,**m.WORLD.identity)
            identity["run_identity_sha256"]=r.digest(identity)
            dump(directory/"input_identity.json",identity)
            report,campaign,kernel=s.run_case(case,base,scenario_bytes,price_bytes,prices,audit)
            inv,checks=project_inventory(campaign,kernel,report["year_range"],m.WORLD.identity)
            write_exports(directory,inv,checks)
            life=life_rows(campaign,kernel,inv)
            dump(directory/"site_lifecycle.json",life)
            dump(directory/"cash_blocks.json",campaign.cash_blocks)
            place=derive_places(directory,inv,report,portfolio,audit,rv,combined,campaign,kernel,identity)
            starts=campaign.started;started_bodies={a["body"] for a in starts}
            residual_rows=[x for x in report["annual_diagnostics"] if "unrounded_money_residual_after_inflow" in x]
            residuals=[D(x["unrounded_money_residual_after_inflow"]) for x in residual_rows]
            maxres=max(residuals,key=abs)
            details=dict(name=name,settings=spec,identity=identity["run_identity_sha256"],
                starts=len(starts),body_starts=len(started_bodies),last_start_year=max(x["year"] for x in starts),
                committed=str(sum((D(x["total_capital_commitment"]) for x in starts),D(0))),
                returned=report["money_returned"],refilled=str(sum((D(x["amount"]) for x in campaign.refill_rows),D(0))),
                # Direct private owner receipts also go back to sponsor funds,
                # unlike delayed public appropriations.
                direct_company_returns=str(sum((D(x["amount"]) for p in campaign.project_states.values() for x in p.return_receipts if x["kind"]=="owner" and p.owner_destination["destination_kind"]!="country_treasury"),D(0))),
                open_sites=sum(x["commission_year"] is not None and x["kernel_status"]=="OPERATING" for x in life),
                operating_in_2226=sum(x["operating_in_final_year"] for x in life),
                exhausted=[x["body"] for x in life if x["exhausted"]],
                closed=[x["body"] for x in life if x["kernel_status"]=="CLOSED"],
                profitable_cash_blocked=sorted({x["body"] for x in campaign.cash_blocks if x["profitable"]}),
                formerly_unaffordable_now_started=sorted((started_bodies-old_starts)&poor),
                earlier_starts_previously_deferred=sorted({x["body"] for x in starts if x["body"] in poor and x["year"]<next((a["year"] for y in old_report["per_year"] for a in y["dominant_started"] or [] if a["body"]==x["body"]),99999)}),
                exact_callback_max_residual=str(maxres),
                residual_not_recorded_years=[x["year"] for x in report["annual_diagnostics"] if "unrounded_money_residual_after_inflow" not in x],
                nonzero_residual_years=[dict(year=x["year"],residual=x["unrounded_money_residual_after_inflow"]) for x in residual_rows if D(x["unrounded_money_residual_after_inflow"])!=0],
                max_equivalent_extractions_used=str(max(D(x["equivalent_extractions_used"]) for x in life)),
                sales=report["sales"],runtime_seconds=report["runtime_seconds"],**place)
            if name==cfg["site_life_runs"][0]["name"]:
                details["baseline_comparison"]=compare_old(report,inv,life,old_report,old_inv)
                details["baseline_money_committed_difference"]=str(D(details["committed"])-D(old_checks["total_committed"]))
                details["baseline_refill_difference"]=str(D(details["refilled"])-D(old_checks["public_refilled"]))
            else:
                if spec["site_lifetime_years"]==cfg["site_life_runs"][0]["site_lifetime_years"]:
                    original=json.loads((HERE/cfg["site_life_runs"][0]["name"]/"site_lifecycle.json").read_text())
                    previous={x["project_id"]:x for x in original}
                    details["reserve_differences"]=[dict(body=x["body"],family=x["family"],before=previous[x["project_id"]]["authored_recoverable"],
                        after=x["authored_recoverable"],exhausted_before=previous[x["project_id"]]["exhausted"],exhausted_after=x["exhausted"])
                        for x in life if x["authored_recoverable"]!=previous[x["project_id"]]["authored_recoverable"]]
            after=r.sha(r.DB.read_bytes());assert after==before
            details["database_sha256_after"]=after
            dump(directory/"summary.json",details)
            results.append(details)
            print("DONE",name,json.dumps({k:v for k,v in details.items() if k not in ("nonzero_residual_years","reserve_differences","status_counts")}),flush=True)
        after=r.sha(r.DB.read_bytes());assert after==before
        dump(HERE/"results.json",dict(world_id=cfg["world_id"],authored_settings_sha256=AUTH_HASH,
            original_control_sha256=control,ceres_equivalence=parity,selector_firewall=firewall,
            db_before=before,db_after=after,runs=results))
        print("DB_AFTER",after,flush=True)
    finally:
        m.WORLD.close()

if __name__=="__main__":main()
