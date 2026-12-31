"""Exact live-output checks and comparison with Step 1 (not a replay input)."""
from collections import Counter
from decimal import Decimal as D

from inventory import lookup
from study import select_family, VIEW_FIELDS
from simulation.offworld_mvp.build8.return_routing import DESTINATIONS, SOURCE


def check_replay(campaign,kernel,inventory,checks,config,report,old_inventory,baseline_family,baseline_owner_type):
    rows=inventory["assets"]
    for key in ("projects_missing_from_table","table_projects_without_resolution",
                "assets_missing_from_table","table_assets_missing_from_kernel",
                "table_assets_missing_from_physical_history","missing_decision_references"):
        assert not checks[key],(key,checks[key])
    assert checks["duplicate_asset_rows"]==0
    assert len(rows)==checks["projects_reached_commissioning"]==checks["kernel_productive_assets"]==checks["physical_commission_records"]
    assert set(inventory["sponsor_catalog"])==set(config["sponsor_owner_types"])
    assert len(report["per_year"])==inventory["year_range"][1]-inventory["year_range"][0]+1
    studies={s["observation_id"]:s for s in campaign.studies if s["observation_id"]}
    by_observation={}
    by_body={}
    table=config["material_families"]
    for view in campaign.family_studies:
        study=studies[view["observation_id"]]
        assert study["disbursement_id"]==view["study_receipt"] and study["year"]==view["year"]
        assert study["body"]==view["body"] and study["sponsor"]==view["sponsor"]
        assert view["observation_id"] in kernel.agents[view["sponsor"]].information
        assert select_family({k:view[k] for k in VIEW_FIELDS},table)==view["preferred_family"]
        if view["body"] in by_body:
            assert by_body[view["body"]]==view["families_found"]
        by_body[view["body"]]=view["families_found"]
        by_observation[view["observation_id"]]=view
    starts={x["project_id"]:x for x in campaign.started}
    assert len(starts)==len(campaign.project_states)==report["projects_started"]
    maximum_price=max(D(v["unit_sale_price"]) for v in table.values())
    pursued={f:set() for f in table}
    global_highest=set()
    found_highest=set()
    txs={tx.id:tx for tx in kernel.state.transactions}
    owner_receipt_counts=Counter()
    owner_return_totals=Counter()
    appropriation_counts=Counter()
    pending=[]
    for p in campaign.project_states.values():
        view=by_observation[p.definition["family_study_observation"]]
        assert view["study_receipt"]==p.definition["family_study_receipt"]==starts[p.project]["study_receipt"]
        assert view["review_result"]=="SUPPORTS_ADVANCE"
        assert view["sponsor"]==p.sponsor and view["body"]==p.body
        f=p.definition["material_family"]
        assert f==view["preferred_family"] and p.family==table[f]
        pursued[f].add(p.body)
        if D(table[f]["unit_sale_price"])==maximum_price:
            global_highest.add(p.body)
        if D(table[f]["unit_sale_price"])==max(D(table[x]["unit_sale_price"]) for x in view["families_found"]):
            found_highest.add(p.body)
        owner_type=config["sponsor_owner_types"][p.sponsor]
        kind,delay=DESTINATIONS[(SOURCE,owner_type)]
        country=kernel.agents[p.sponsor].node_id.removeprefix("EARTH:")
        owner="STATE:"+country if owner_type=="public_agency" else p.sponsor
        destination="treasury:"+country if owner_type=="public_agency" else kernel.agents[p.sponsor].account_id
        assert kernel.state.projects[p.project].owners=={owner:D(1)}
        assert p.owner_destination["owner_type"]==owner_type and p.owner_destination["account"]==destination
        assert p.owner_destination["delay_years"]==delay and p.owner_destination["destination_kind"]==kind
        appropriations={a["source_return_tx"]:a for a in p.appropriations}
        assert len(appropriations)==len(p.appropriations)
        for receipt in p.return_receipts:
            if receipt["kind"]!="owner":continue
            tx=txs[receipt["return_tx"]]
            assert tx.destination_account==destination and tx.amount==D(receipt["amount"]) and tx.year==receipt["year"]
            owner_receipt_counts[owner_type]+=1
            owner_return_totals[owner_type]+=tx.amount
            if owner_type=="private_company":
                assert receipt["return_tx"] not in appropriations
            elif receipt["year"]+delay<=inventory["year_range"][1]:
                a=appropriations[receipt["return_tx"]]
                assert a["paid_year"]==receipt["year"]+delay
                assert D(a["amount"])==tx.amount*D(config["treasury_return_appropriation_share_levels"][0])
                refill=txs[a["tx"]]
                assert refill.source_account==destination and refill.destination_account==kernel.agents[p.sponsor].account_id
                assert refill.year==a["paid_year"] and refill.amount==D(a["amount"])
                appropriation_counts[owner_type]+=1
            else:
                assert receipt["return_tx"] not in appropriations
                pending.append({"body":p.body,"receipt":receipt["return_tx"],"eligible_year":receipt["year"]+delay})
    for r in rows:
        assert r["family_pursued"] in r["families_found"]
        assert r["families_found"]==by_observation[r["family_study_observation"]]["families_found"]
        assert r["owner_type"]==config["sponsor_owner_types"][r["sponsor"]]
    for year in range(inventory["year_range"][0],inventory["year_range"][1]+1):
        assert sum(len(lookup(inventory,b,year)) for b in inventory["body_catalog"])==sum(r["year_commissioned"]<=year for r in rows)
    old={r["body"]:r for r in old_inventory["assets"]}
    new={r["body"]:r for r in rows}
    assert len(old)==len(old_inventory["assets"]) and len(new)==len(rows)
    changes={}
    for b in sorted(set(old)|set(new)):
        if b not in old:changes[b]={"added":new[b]}
        elif b not in new:changes[b]={"removed":old[b]}
        else:
            before=dict(old[b],family_pursued=baseline_family,owner_type=baseline_owner_type)
            differences={f:{"old":before[f],"new":new[b][f]} for f in
                         ("owner","owner_type","family_pursued","year_commissioned","project_id","sponsor") if before[f]!=new[b][f]}
            if differences:changes[b]=differences
    counts=Counter(f for families in by_body.values() for f in families)
    return {
        "projects_started":len(starts),"projects_finished_operations":len(campaign.project_completed),
        "started_not_commissioned":sorted(p.body for p in campaign.project_states.values() if p.project not in {r["project_id"] for r in rows}),
        "bodies_studied":len(by_body),"unobserved_bodies":sorted(set(inventory["body_catalog"])-set(by_body)),
        "no_family_found":sorted(b for b,fs in by_body.items() if not fs),
        "bodies_with_family_found":{f:counts[f] for f in table},
        "bodies_with_multiple_families":sum(len(fs)>1 for fs in by_body.values()),
        "study_findings_by_body":by_body,
        "bodies_pursued_by_family":{f:len(bs) for f,bs in pursued.items()},
        "assets_by_family":dict(Counter(r["family_pursued"] for r in rows)),
        "bodies_pursued_highest_table_price":len(global_highest),
        "bodies_pursued_highest_found_price":len(found_highest),
        "assets_by_owner_type":dict(Counter(r["owner_type"] for r in rows)),
        "owner_receipt_counts":dict(owner_receipt_counts),
        "owner_return_totals":{k:str(v) for k,v in owner_return_totals.items()},
        "public_appropriation_count":sum(appropriation_counts.values()),
        "public_appropriations_pending":pending,
        "bodies_added":sorted(set(new)-set(old)),
        "bodies_removed":sorted(set(old)-set(new)),
        "bodies_retained_changed":sorted(set(changes)&set(old)&set(new)),
        "body_changes":changes,
        "bodies_without_assets":sorted(set(inventory["body_catalog"])-set(new)),
        "sponsors_without_assets":sorted(set(inventory["sponsor_catalog"])-{r["sponsor"] for r in rows}),
        "money_returned":report["money_returned"],
        "total_committed":str(sum((D(x["total_capital_commitment"]) for x in campaign.started),D(0))),
        "public_refilled":str(sum((D(x["amount"]) for x in campaign.refill_rows),D(0))),
        "transactions":len(kernel.state.transactions),
        "max_absolute_existing_decimal_callback_residual":str(max(abs(D(r["unrounded_money_residual_after_inflow"])) for r in campaign.diagnostic_rows)),
        "lookup_combinations":len(inventory["body_catalog"])*len(report["per_year"]),
    }
