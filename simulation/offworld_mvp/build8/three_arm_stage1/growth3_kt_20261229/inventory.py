"""Sponsor-visible inventory projection for the existing TEST_ONLY full-clock run."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

FIELDS = ("asset_id", "body", "thing_type", "owner", "year_commissioned",
          "project_id", "sponsor", "decision_reference", "families_found",
          "family_pursued", "owner_type", "family_study_observation",
          "family_study_receipt", "world_id")


def lookup(inventory, body, year):
    body = body.upper()
    if body not in inventory["body_catalog"]:
        raise ValueError(f"Unknown body: {body}")
    if not inventory["year_range"][0] <= year <= inventory["year_range"][1]:
        raise ValueError(f"Year outside replay clock: {year}")
    return [r for r in inventory["assets"]
            if r["body"] == body and r["year_commissioned"] <= year]


def project_inventory(campaign, kernel, year_range, world_identity):
    projects = {p.project: p for p in campaign.project_states.values()}
    starts = {r["project_id"]: r for r in campaign.started}
    resolved = [r for r in kernel.development_resolution_records
                if r.outcome.value == "OPERATING" and r.project_id in projects]
    rows, decisions, missing_refs = [], {}, []
    development={}
    for e in kernel.events:
        if e.action.value=="DEVELOP" and e.result=="DEVELOPMENT" and e.inputs:
            development.setdefault(e.inputs[0],[]).append(e)
    for r in resolved:
        p = projects[r.project_id]
        a = kernel.state.assets.get(r.asset_id)
        if a is None or a.kind.value != "PRODUCTIVE" or a.project_id != p.project:
            continue
        owner = kernel.state.projects[p.project].owners
        start = starts.get(p.project)
        events = [e for e in development.get(p.project,())
                  if start is not None and e.year == start["year"]
                  and e.actor_id == p.sponsor and e.action.value == "DEVELOP"
                  and e.result == "DEVELOPMENT" and e.inputs
                  and e.inputs[0] == p.project
                  and e.id in kernel.agents[p.sponsor].history]
        ref = events[0].id if len(events) == 1 else None
        if ref is None:
            missing_refs.append({"body": p.body, "project_id": p.project,
                                 "matching_start_events": len(events)})
        else:
            e = events[0]
            decisions[ref] = {"year": e.year, "sponsor": e.actor_id,
                              "project_id": p.project, "action": e.action.value,
                              "result": e.result, "parent_ids": list(e.parent_ids)}
        rows.append(dict(asset_id=a.id, body=p.body, thing_type=a.kind.value,
                         owner=";".join(sorted(owner)), year_commissioned=r.year,
                         project_id=p.project, sponsor=p.sponsor,
                         decision_reference=ref, families_found=p.definition["families_found"],
                         family_pursued=p.definition["material_family"],
                         owner_type=p.owner_destination["owner_type"],
                         family_study_observation=p.definition["family_study_observation"],
                         family_study_receipt=p.definition["family_study_receipt"],
                         world_id=world_identity["world_id"]))

    rows.sort(key=lambda r: (r["year_commissioned"], r["body"], r["asset_id"]))
    table_ids = {r["asset_id"] for r in rows}
    table_projects = {r["project_id"] for r in rows}
    lifecycle_ids = {x["asset"] for p in projects.values() for x in p.physical
                     if x["stage"] == "COMMISSIONED"}
    resolved_projects = {r.project_id for r in resolved}
    kernel_ids = {a.id for a in kernel.state.assets.values()
                  if a.kind.value == "PRODUCTIVE" and a.project_id in projects}
    names = {p.project: p.body for p in projects.values()}
    asset_names = {p.asset: p.body for p in projects.values()}
    by_year = Counter(r["year_commissioned"] for r in rows)
    count = 0
    cumulative = []
    for year in range(year_range[0], year_range[1] + 1):
        count += by_year[year]
        cumulative.append({"year": year, "commissioned": by_year[year], "cumulative_assets": count})
    years = [r["year_commissioned"] for r in rows]
    inventory = {
        "classification": "TEST_ONLY_NONCANON",
        **world_identity,
        "study_family_findings": campaign.family_studies,
        "year_range": list(year_range),
        "body_catalog": list(campaign.bodies),
        "sponsor_catalog": sorted(campaign.requesters),
        "assets": rows,
        "start_decisions": decisions,
        "decision_reference_kind": "existing sponsor DEVELOP/DEVELOPMENT causal event ID",
        "selector_decision_id": "Not emitted; no fabricated ID. The sponsor's actual development-start event is retained.",
    }
    checks = {
        "assets": len(rows), "projects_reached_commissioning": len(resolved_projects),
        "kernel_productive_assets": len(kernel_ids), "physical_commission_records": len(lifecycle_ids),
        "body_catalog_count": len(inventory["body_catalog"]),
        "sponsor_catalog_count": len(inventory["sponsor_catalog"]),
        "bodies_with_asset": len({r["body"] for r in rows}),
        "sponsors_with_asset": len({r["sponsor"] for r in rows}),
        "first_commissioning_year": min(years, default=None),
        "last_commissioning_year": max(years, default=None),
        "projects_missing_from_table": [{"body": names[p], "project_id": p}
                                         for p in sorted(resolved_projects - table_projects)],
        "table_projects_without_resolution": [{"body": names[p], "project_id": p}
                                              for p in sorted(table_projects - resolved_projects)],
        "assets_missing_from_table": [{"body": asset_names.get(a), "asset_id": a}
                                      for a in sorted((kernel_ids | lifecycle_ids) - table_ids)],
        "table_assets_missing_from_kernel": sorted(table_ids - kernel_ids),
        "table_assets_missing_from_physical_history": sorted(table_ids - lifecycle_ids),
        "duplicate_asset_rows": len(rows) - len(table_ids),
        "missing_decision_references": missing_refs,
        **world_identity,
        "cumulative_by_year": cumulative,
    }
    return inventory, checks


def write_exports(directory, inventory, checks):
    directory = Path(directory)
    (directory / "inventory.json").write_text(json.dumps(inventory, indent=2, sort_keys=True) + "\n")
    for filename, rows, fields in (
        ("inventory.csv", inventory["assets"], FIELDS),
        ("cumulative_by_year.csv", [dict(r,world_id=inventory["world_id"]) for r in checks["cumulative_by_year"]], ("year", "commissioned", "cumulative_assets", "world_id")),
    ):
        with (directory / filename).open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows({k: json.dumps(v, separators=(",", ":")) if isinstance(v,list) else v
                         for k,v in row.items()} for row in rows)
    (directory / "checks.json").write_text(json.dumps(checks, indent=2, sort_keys=True) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Read the commissioned assets at a body and year.")
    parser.add_argument("body")
    parser.add_argument("year", type=int)
    args = parser.parse_args()
    inventory = json.loads(Path(__file__).with_name("inventory.json").read_text())
    print(json.dumps(lookup(inventory, args.body, args.year), indent=2))


if __name__ == "__main__":
    main()
