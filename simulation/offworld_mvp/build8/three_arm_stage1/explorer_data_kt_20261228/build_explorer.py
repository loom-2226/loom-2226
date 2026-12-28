"""Compact, exact projection of the verified V0 snapshots; no simulation or world-truth reader."""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

H = Path(__file__).resolve().parent
ROOT = H.parents[4]
CFG = json.loads((H / "explorer_settings.json").read_text())
BASE = H.parent.relative_to(ROOT).as_posix()
WORLD = H.parent / CFG["world_folder"]
W = BASE + "/" + CFG["world_folder"] + "/"
O = BASE + "/" + CFG["owner_folder"] + "/"
INPUTS = {}
F = Fraction

def sha(data):
    return hashlib.sha256(data).hexdigest()

def filehash(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def git(rev, path):
    b = subprocess.check_output(["git", "-C", str(ROOT), "show", rev + ":" + path])
    INPUTS[rev + ":" + path] = (len(b), sha(b))
    return b

def w(path):
    return git(CFG["world_commit"], W + path)

def o(path):
    return git(CFG["owner_commit"], O + path)

def rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))

def index(rr, key):
    d = {x[key]: x for x in rr}
    assert len(d) == len(rr), ("duplicate", key)
    return d

def exact_decimal(f):
    """Render a finite rational in decimal without rounding."""
    f = F(f)
    sign = "-" if f < 0 else ""
    n, d = abs(f.numerator), f.denominator
    a = b = 0
    while d % 2 == 0:
        d //= 2
        a += 1
    while d % 5 == 0:
        d //= 5
        b += 1
    assert d == 1
    places = max(a, b)
    digits = str(n * 2 ** (places - a) * 5 ** (places - b)).zfill(places + 1)
    if not places:
        return sign + digits
    return sign + digits[:-places] + "." + digits[-places:]

HEADERS = {
    "body_catalog.csv": "body_id name class parent_body_id catalog_status orbit_semimajor_axis orbit_unit mean_radius radius_unit mass mass_unit",
    "body_year.csv": "body_id year status residents base_jobs service_jobs paid_local_jobs births deaths departures commissioned_sites_to_date sites_operating local_capacity_projects_to_date orbital_nodes sales_that_year distinct_owners surface_status orbital_status institutions_status populations_status flows_status local_capacity_status",
    "projects.csv": "project_id body_id kind family need owner operator start_year year_commissioned funding_source decision_reference study_reference funding_decision_reference parent_project stopped_operating_year",
    "canon_comparison.csv": "body_id year canon_population label",
    "yearly_totals.csv": "year residents outposts settlements sites_operating projects_started sales idle_mine_balance",
    "limitations.csv": "limitation_id wording source target applies_to_file applies_to_columns",
}
HEADERS = {k: v.split() for k, v in HEADERS.items()}

def checked_row(name, row):
    if set(row) != set(HEADERS[name]):
        raise ValueError("allow-list violation in " + name)
    if any(type(v) not in (str, int, type(None)) for v in row.values()):
        raise ValueError("non-scalar in " + name)
    return {k: "" if row[k] is None else str(row[k]) for k in HEADERS[name]}

def write_table(name, expected):
    expected = [checked_row(name, x) for x in expected]
    with (H / name).open("w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=HEADERS[name], lineterminator="\n")
        wr.writeheader()
        wr.writerows(expected)
    with (H / name).open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        assert rd.fieldnames == HEADERS[name]
        actual = [checked_row(name, row) for row in rd]
    assert actual == expected, ("CSV projection differences", name)
    return actual

TARGET_COLS = {
    "SURFACE_INFRASTRUCTURE": ("surface_status commissioned_sites_to_date sites_operating distinct_owners", "kind family owner operator year_commissioned stopped_operating_year"),
    "ORBITAL_INFRASTRUCTURE": ("orbital_status orbital_nodes", ""),
    "INSTITUTIONS": ("institutions_status distinct_owners", "owner operator"),
    "POPULATIONS": ("populations_status status residents base_jobs service_jobs paid_local_jobs births deaths departures", ""),
    "FLOWS": ("flows_status sales_that_year", ""),
    "LOCAL_CAPACITY": ("local_capacity_status local_capacity_projects_to_date paid_local_jobs distinct_owners", "kind need owner year_commissioned"),
}
POP_MAP = dict(residents="residents", base_jobs="site_jobs", service_jobs="inherited_service_jobs",
               paid_local_jobs="local_jobs", births="births", deaths="deaths", departures="departures")
FUNDING = {"INITIAL_SPONSOR_FINANCIER": "initial", "RETURN_FUNDED": "return-funded",
           "OWNER_REINVESTMENT": "owner reinvestment", "SETTLEMENT_INVESTMENT": "settlement investment"}

def main():
    db = ROOT / "data/LOOM_2226.sqlite3"
    before = filehash(db)
    assert before == CFG["expected_database_sha256"]
    identity = json.loads(w("world_identity.json"))
    ws = json.loads(w("world_settings.json"))
    assert identity["world_identity_sha256"] == CFG["expected_world_identity_sha256"]
    assert identity["source_commit"] == CFG["owner_commit"]
    assert identity["world_settings_sha256"] == sha(w("world_settings.json"))
    run = "runs/" + ws["source_run"] + "/"
    runid = json.loads(w(run + "input_identity.json"))
    assert runid["recorded_control_hash"] == CFG["expected_recorded_control_sha256"]
    assert runid["control_recomputed"] is False
    assert json.loads(o(run + "input_identity.json"))["recorded_control_hash"] == runid["recorded_control_hash"]
    schema = {}
    exec(compile(w("world_schema.py"), "world_schema.py", "exec"), schema)
    validate = schema["validate"]
    validate(ws, schema["SETTINGS"])
    validate(identity, schema["IDENTITY"])
    catalog = json.loads(git(CFG["world_commit"], CFG["catalog_path"]))
    inv = json.loads(o(run + "inventory.json"))
    bodies = index(catalog["bodies"], "semantic_key")
    assert len(bodies) == CFG["expected_bodies"] == catalog["eligible_count"]
    assert set(bodies) == set(inv["body_catalog"])
    assert len(inv["sponsor_catalog"]) == CFG["expected_sponsors"]
    years = list(range(inv["year_range"][0], inv["year_range"][1] + 1))
    assert len(years) == CFG["expected_years"]
    # Only the public structural catalog columns are authoritative. No candidate physical values.
    catalog_rows = [dict(body_id=b, name=d["canonical_name"], **{"class": d["body_class"]},
                         parent_body_id=d["parent_body_id"], catalog_status=d["status_lexeme"],
                         orbit_semimajor_axis=None, orbit_unit=None, mean_radius=None, radius_unit=None,
                         mass=None, mass_unit=None) for b, d in sorted(bodies.items())]
    projects = json.loads(w("shared/projects.json"))
    recs = json.loads(w("shared/records.json"))
    limits = json.loads(w("limitations.json"))
    validate(projects, [schema["PROJECT"]])
    validate(recs, [schema["RECORD"]])
    validate(limits, schema["LIMITS"])
    P = index(projects, "project_id")
    R = index(recs, "record_id")
    assets = index(inv["assets"], "project_id")
    locals_ = index(json.loads(o(run + "local_capacity_projects.json")), "project_id")
    lives = index(json.loads(o(run + "site_lifecycle.json")), "project_id")
    assert len(assets) == len(lives) == CFG["expected_mining_projects"]
    assert len(locals_) == CFG["expected_local_projects"]
    assert set(assets) == set(lives) and not set(assets) & set(locals_)
    assert set(P) == set(assets) | set(locals_)
    sites = index([r for r in recs if r["target"] == "SURFACE_INFRASTRUCTURE"], "project_id")
    installs = index([r for r in recs if r["target"] == "LOCAL_CAPACITY"], "project_id")
    assert set(sites) == set(assets) and set(installs) == set(locals_)
    assert set(x["sponsor"] for x in projects if x["sponsor"]) <= set(inv["sponsor_catalog"])
    project_rows = []
    for pid, pp in sorted(P.items()):
        if pid in assets:
            a, life, rec = assets[pid], lives[pid], sites[pid]
            assert (pp["body"], pp["owner"], pp["sponsor"], pp["commissioning_year"], pp["decision_reference"]) == (a["body"], a["owner"], a["sponsor"], a["year_commissioned"], a["decision_reference"])
            assert rec["family"] == a["family_pursued"] == life["family"]
            assert pp["start_year"] == life["start_year"]
            family, need, operator = rec["family"], None, pp["sponsor"]
            # Last active commission/sale year, not a kernel closure. Commissioning counts as active.
            stop = None if life["operating_in_final_year"] else (life["last_sale_year"] if life["last_sale_year"] is not None else life["commission_year"])
        else:
            a, rec = locals_[pid], installs[pid]
            assert (pp["body"], pp["owner"], pp["start_year"], pp["commissioning_year"], pp["decision_reference"], rec["need"]) == (a["body"], a["owner"], a["start_year"], a["installed_year"], a["decision_reference"], a["need"])
            family, need, operator, stop = None, rec["need"], None, None
        assert pp["decision_reference"] and pp["owner"]
        project_rows.append(dict(project_id=pid, body_id=pp["body"], kind=pp["kind"], family=family, need=need,
                                 owner=pp["owner"], operator=operator, start_year=pp["start_year"],
                                 year_commissioned=pp["commissioning_year"], funding_source=FUNDING[pp["funding_source"]],
                                 decision_reference=pp["decision_reference"], study_reference=pp["study_observation"],
                                 funding_decision_reference=pp["funding_decision_reference"], parent_project=pp["parent_project"],
                                 stopped_operating_year=stop))
    local_ann = index(rows(o(run + "local_yearly.csv")), "year")
    annual = index(rows(o(run + "yearly.csv")), "year")
    owner_ann = index(rows(w(run + "owner_yearly.csv")), "year")
    old_owner_ann = index(rows(o(run + "owner_yearly.csv")), "year")
    old_body = {(x["body"], int(x["year"])): x for x in rows(o(run + "local_body_year.csv"))}
    assert len(old_body) == len(bodies) * len(years)
    inputs_exact = json.loads(w("exact_O1.json"))
    assert inputs_exact["reference_commit"] == CFG["owner_commit"]
    assert all(e["equal"] for e in inputs_exact["comparison"])
    manifest = index(rows(w("world_manifest.csv")), "path")
    expected_grid = {(b, y) for b in bodies for y in years}
    snapshot_paths = {f"world/{b}/{y}.json" for b, y in expected_grid}
    assert {p for p in manifest if p.startswith("world/")} == snapshot_paths
    for rel in set(manifest) - snapshot_paths:
        blob = w(rel)
        assert sha(blob) == manifest[rel]["sha256"] and len(blob) == int(manifest[rel]["bytes"])
    assert {p.relative_to(WORLD).as_posix() for p in (WORLD / "world").glob("*/*.json")} == snapshot_paths
    threshold = F(ws["settlement_min_expected_residents"])
    occupied = F(ws["original_occupied_min_expected_residents"])
    result, canon = [], {}
    status_counts = defaultdict(Counter)
    local_by_body = defaultdict(set)
    mining_by_body = defaultdict(set)
    for a in locals_.values():
        local_by_body[a["body"]].add(a["project_id"])
    for a in assets.values():
        mining_by_body[a["body"]].add(a["project_id"])
    for b, y in sorted(expected_grid):
        rel = f"world/{b}/{y}.json"
        blob = (WORLD / rel).read_bytes()
        assert sha(blob) == manifest[rel]["sha256"] and len(blob) == int(manifest[rel]["bytes"]), rel
        s = json.loads(blob)
        validate(s, schema["SNAP"])
        assert (s["body"], s["year"], s["world_identity_sha256"], s["run_identity_sha256"]) == (b, y, identity["world_identity_sha256"], identity["run_identity_sha256"])
        pop, targets = s["population"], s["targets"]
        assert set(targets) == set(TARGET_COLS)
        rr = {t: [R[rid] for rid in targets[t]["records"]] for t in targets}
        for t, rec_list in rr.items():
            assert all(r["body"] == b and (r["target"] == t or (t == "POPULATIONS" and r["target"] in ("SURFACE_INFRASTRUCTURE", "LOCAL_CAPACITY"))) for r in rec_list)
            assert len({r["record_id"] for r in rec_list}) == len(rec_list)
            status_counts[t][targets[t]["status"]] += 1
        surface = rr["SURFACE_INFRASTRUCTURE"]
        local = rr["LOCAL_CAPACITY"]
        site_ids = {r["project_id"] for r in surface}
        local_ids = {r["project_id"] for r in local}
        pending = set(s["pending_local_projects"])
        assert site_ids == {p for p in mining_by_body[b] if P[p]["commissioning_year"] <= y}
        assert local_ids == {p for p in local_by_body[b] if P[p]["commissioning_year"] <= y}
        assert local_ids | pending == {p for p in local_by_body[b] if P[p]["start_year"] <= y}
        assert set(s["operating_projects"]) <= site_ids
        active = {p for p in site_ids if y == lives[p]["commission_year"] or y in lives[p]["sale_years"]}
        assert active == set(s["operating_projects"])
        label = "SETTLEMENT" if F(pop["residents"]) >= threshold else ("OUTPOST" if F(pop["residents"]) > 0 else "NONE_HERE")
        assert label == pop["settlement_label"]
        body_row = dict(body_id=b, year=y, status=label,
                        **{k: pop[v] for k, v in POP_MAP.items()},
                        commissioned_sites_to_date=len(surface), sites_operating=len(active),
                        local_capacity_projects_to_date=len(local_ids | pending), orbital_nodes=len(rr["ORBITAL_INFRASTRUCTURE"]),
                        sales_that_year=len(rr["FLOWS"]),
                        distinct_owners=len({r["owner"] for r in surface + local}),
                        surface_status=targets["SURFACE_INFRASTRUCTURE"]["status"],
                        orbital_status=targets["ORBITAL_INFRASTRUCTURE"]["status"],
                        institutions_status=targets["INSTITUTIONS"]["status"],
                        populations_status=targets["POPULATIONS"]["status"],
                        flows_status=targets["FLOWS"]["status"],
                        local_capacity_status=targets["LOCAL_CAPACITY"]["status"])
        for v in POP_MAP.values():
            assert F(pop[v]) == F(old_body[b, y][v]), (b, y, v)
        result.append(body_row)
        cr = s["canon_comparison"]
        if b not in canon:
            canon[b] = cr
        assert canon[b] == cr
    old_canon = index(rows(o(ws["canon_reference"])), "body")
    canon_rows = []
    for b, cr in sorted(canon.items()):
        source = old_canon[b]["canon_2226_biological"]
        assert (cr["population"] or "") == source
        canon_rows.append(dict(body_id=b, year=cr["year"], canon_population=cr["population"], label=CFG["canon_label"]))
    assert len(result) == len(expected_grid)
    # Exact annual reconciliation using rational arithmetic, no epsilon or rounding.
    sums = defaultdict(Counter)
    starts, mining_starts, local_starts = Counter(), Counter(), Counter()
    for pid, pp in P.items():
        starts[pp["start_year"]] += 1
        (mining_starts if pid in assets else local_starts)[pp["start_year"]] += 1
    for row in result:
        t = sums[row["year"]]
        for k in POP_MAP:
            t[k] += F(row[k])
        for k in ("sites_operating", "sales_that_year"):
            t[k] += row[k]
        t[row["status"]] += 1
        t["sub_occupied"] += 0 < F(row["residents"]) < occupied
    totals = []
    for y in years:
        t = sums[y]
        ya, la, oa = annual[str(y)], local_ann[str(y)], owner_ann[str(y)]
        for k, v in POP_MAP.items():
            assert t[k] == F(la[v]), (y, k)
        assert t["residents"] == F(ya["residents"])
        assert t["sites_operating"] == int(ya["sites_operating"])
        assert t["OUTPOST"] + t["SETTLEMENT"] == int(la["settlements"]) + t["sub_occupied"]
        assert int(la["settlements"]) == int(ya["settlements"])
        assert starts[y] == int(la["projects_started"]) == mining_starts[y] + local_starts[y]
        assert mining_starts[y] == int(la["site_projects_started"]) == int(ya["projects_started"])
        assert local_starts[y] == int(la["local_projects_started"])
        assert t["sales_that_year"] == sum(x["sale_years"].count(y) for x in lives.values())
        assert F(oa["stranded_balance"]) == F(ya["stranded_balance"]) == F(old_owner_ann[str(y)]["stranded_balance"])
        totals.append(dict(year=y, residents=exact_decimal(t["residents"]), outposts=t["OUTPOST"], settlements=t["SETTLEMENT"],
                           sites_operating=t["sites_operating"], projects_started=starts[y], sales=t["sales_that_year"], idle_mine_balance=oa["stranded_balance"]))
    summary = json.loads(w(run + "summary.json"))
    assert sum(x["sales"] for x in totals) == summary["place"]["record_counts"]["FLOWS"]
    assert totals[-1]["sites_operating"] == summary["sites_operating_" + str(years[-1])]
    assert F(totals[-1]["residents"]) == F(summary["residents_" + str(years[-1])])
    assert totals[-1]["outposts"] + totals[-1]["settlements"] - sums[years[-1]]["sub_occupied"] == summary["settlements_" + str(years[-1])]
    assert F(totals[-1]["idle_mine_balance"]) == F(summary["stranded_balance"])
    actual_status = json.loads(w("world_checks.json"))["status_counts"]
    for target, counts in actual_status.items():
        assert all(status_counts[target][k] == n for k, n in counts.items())
    limit_rows = []
    for item in limits:
        for t in item["targets"]:
            if t == "ALL":
                mappings = [(name, "*") for name in HEADERS if name != "limitations.csv"]
            else:
                bc, pc = TARGET_COLS[t]
                mappings = [("body_year.csv", bc)]
                if pc:
                    mappings += [("projects.csv", pc)]
                annual_columns = {"POPULATIONS": "residents outposts settlements", "FLOWS": "sales",
                                  "SURFACE_INFRASTRUCTURE": "sites_operating projects_started idle_mine_balance",
                                  "LOCAL_CAPACITY": "projects_started"}
                if t in annual_columns:
                    mappings += [("yearly_totals.csv", annual_columns[t])]
            for name, cols in mappings:
                assert cols == "*" or set(cols.split()) <= set(HEADERS[name])
                limit_rows.append(dict(limitation_id=item["id"], wording=item["wording"], source=item["source"],
                                       target=t, applies_to_file=name, applies_to_columns=cols))
    tables = dict(zip(HEADERS, [catalog_rows, result, project_rows, canon_rows, totals, limit_rows]))
    for name, data in tables.items():
        injected = dict(data[0], hidden_world_value="injected test")
        try:
            checked_row(name, injected)
        except ValueError:
            pass
        else:
            raise AssertionError("hidden-field injection accepted")
        tables[name] = write_table(name, data)
    # Reconcile the actual serialized table, including uniqueness and exact annual sums.
    written = tables["body_year.csv"]
    assert {(r["body_id"], int(r["year"])) for r in written} == expected_grid and len(written) == len(expected_grid)
    assert {r["project_id"] for r in tables["projects.csv"]} == set(P)
    assert all(r == checked_row("body_year.csv", s) for r, s in zip(written, result))
    after = filehash(db)
    assert after == before
    checks = {
        "classification": CFG["classification"], "world_identity_sha256": identity["world_identity_sha256"],
        "run_identity_sha256": identity["run_identity_sha256"], "settings_sha256": filehash(H / "explorer_settings.json"),
        "database_before": before, "database_after": after, "recorded_control_sha256": runid["recorded_control_hash"],
        "control_recomputed": False, "bodies": len(bodies), "sponsors_in_roster": len(inv["sponsor_catalog"]),
        "years": len(years), "first_year": years[0], "last_year": years[-1], "body_year_rows": len(written),
        "duplicate_or_missing_body_year": 0, "snapshot_hashes_verified": len(snapshot_paths), "body_year_value_differences": 0,
        "annual_reconciliation_differences": 0, "annual_years_reconciled": len(years), "project_missing_either_direction": 0, "mining_projects": len(assets),
        "local_projects": len(locals_), "sales_counts": sum(x["sales"] for x in totals),
        "canon_figures": sum(r["canon_population"] != "" for r in tables["canon_comparison.csv"]),
        "hidden_injections_rejected": len(tables), "unexpected_csv_fields": 0,
        "settlement_min_expected_residents": ws["settlement_min_expected_residents"],
        "original_occupied_min_expected_residents": ws["original_occupied_min_expected_residents"],
        "final_year": totals[-1],
        "blank_columns": {name: {k: sum(r[k] == "" for r in data) for k in HEADERS[name] if any(r[k] == "" for r in data)} for name, data in tables.items()},
        "csv_files": {name: {"rows": len(data), "bytes": (H / name).stat().st_size} for name, data in tables.items()},
        "funding_sources": dict(Counter(r["funding_source"] for r in tables["projects.csv"])),
    }
    (H / "checks.json").write_text(json.dumps(checks, indent=2, sort_keys=True) + "\n")
    # The committed world manifest hashes every uncommitted snapshot; all other inputs are git blobs.
    entries = [{"role": "input", "path": k, "bytes": v[0], "sha256": v[1]} for k, v in sorted(INPUTS.items())]
    for p in sorted(H.iterdir()):
        if p.is_file() and p.name != "hashes.csv":
            entries.append(dict(role="output" if p.name in tables or p.name == "checks.json" else "release", path=p.name,
                                bytes=p.stat().st_size, sha256=filehash(p)))
    with (H / "hashes.csv").open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=["role", "path", "bytes", "sha256"], lineterminator="\n")
        wr.writeheader()
        wr.writerows(entries)
    size = sum(p.stat().st_size for p in H.iterdir() if p.is_file())
    assert size <= CFG["maximum_total_mib"] * 2**20, size
    print(json.dumps(checks, indent=2, sort_keys=True))
    print("TOTAL_BYTES", size, "PYTHON", sys.version.split()[0])

if __name__ == "__main__":
    main()
