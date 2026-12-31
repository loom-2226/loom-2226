"""Step 5: derived expected-resident ledger; no simulation or hidden-world access."""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import platform
import re
import sqlite3
import subprocess
import sys
import time
from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
CFG = HERE / "settings.json"
PRESENT, NONE, UNMODELED = "PRESENT", "NONE_HERE", "NOT_MODELED"
TARGETS = ("SURFACE_INFRASTRUCTURE", "ORBITAL_INFRASTRUCTURE", "POPULATIONS", "INSTITUTIONS", "FLOWS")
COMMON = set("body decision_reference end_year family_pursued kind owner owner_type project_id record_id sponsor start_year target".split())
EXTRAS = {
    "SURFACE_INFRASTRUCTURE": "capacity capacity_basis capital_basis capital_invested capital_unit operation_calendar_years operation_elapsed_years operation_end_year operation_start_year size_class",
    "ORBITAL_INFRASTRUCTURE": "qualifying_annual_quantity quantity_unit threshold trigger_sale_transaction",
    "JOBS_AND_CREW": "capacity crew jobs staff_per_capacity",
    "RESIDENT_PRESENCE": "jobs_threshold qualifying_consecutive_years resident_headcount resident_headcount_status resident_presence",
    "INSTITUTIONS": "local_institutions_status",
    "FLOWS": "destination_location destination_market destination_recorded quantity quantity_unit reference_direction reference_flight_days reference_flight_days_status reference_quote_source reference_quote_year sale_record_basis sale_transaction_ref shipment_count shipment_travel_days ships_status what year",
}
TARGET_KEYS = set("body_catalog classification no_economic_feedback orbital_missing_amount_from_year records run_identity_sha256 settings_sha256 sponsor_catalog world_id year_range".split())
SOURCE_COLUMNS = ["body", "year", *TARGETS, "RESIDENT_PRESENCE", "RESIDENT_HEADCOUNT", "LOCAL_INSTITUTIONS", "SHIPS"]
EXTRA_COLUMNS = ["STEP3_POPULATIONS", "STEP3_RESIDENT_PRESENCE", "BASE_JOBS", "SERVICE_JOBS", "HOUSING_CAPACITY", "REQUIRED_IMPORTS", "DEPARTURES", "FOUNDING",
                 "INCOME_GAP_MIGRATION", "COHORTS", "IMPORTS_DELIVERED", "project_id", "decision_reference", "sponsor", "founding_year",
                 "base_jobs", "service_jobs", "housing_capacity", "resident_headcount", "births", "deaths", "founders_from_earth", "departures_to_earth", "required_import_tonnes", "earth_net_person_transfer"]
COLUMNS = SOURCE_COLUMNS + EXTRA_COLUMNS

def ensure(condition, message):
    if not condition:
        raise ValueError(message)

def read(path):
    return json.loads(path.read_text())

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")

def write_csv(path, columns, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(columns)
        w.writerows(rows)

def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()

def describe(path):
    return dict(path=str(path.relative_to(REPO)), bytes=path.stat().st_size, sha256=sha(path),
                tracked=bool(git("ls-files", str(path.relative_to(REPO)))))

def committed(path, revision):
    rel = str(path.relative_to(REPO))
    ensure(git("hash-object", str(path)) == git("rev-parse", f"{revision}:{rel}"), f"source differs from committed blob: {rel}")

def active(record, year):
    return record["start_year"] <= year and (record["end_year"] is None or year <= record["end_year"])

def validate_record(r):
    key = r.get("kind") if r.get("target") == "POPULATIONS" else r.get("target")
    ensure(key in EXTRAS and set(r) == COMMON | set(EXTRAS[key].split()), "sponsor target schema violation")
    ensure(all(x is None or type(x) in (str, int, bool) for x in r.values()), "non-scalar target field")
    ensure(all(isinstance(r[k], str) and r[k] for k in ("body", "project_id", "decision_reference", "sponsor", "record_id")), "missing trace")

def validate_dataset(data):
    ensure(set(data) == TARGET_KEYS and data["no_economic_feedback"] is True, "sponsor target dataset schema violation")
    for r in data["records"]:
        validate_record(r)

def status(value):
    return PRESENT if value > 0 else NONE

def num(value):
    return format(value, "f")

def normalize(value):
    return re.sub(r"[^A-Z0-9]", "", value.upper())

def load_source(directory, cfg, identity):
    files = [directory / f for f in ("targets.json", "body_year_status.json", "inventory.json", "input_identity.json", "checks.json")]
    for p in files:
        committed(p, cfg["source_commit"])
    target, cells, inv, old_identity, checks = map(read, files)
    validate_dataset(target)
    ensure(old_identity["control_hash"] == cfg["expected_control_sha256"], "source control mismatch")
    ensure(target["body_catalog"] == inv["body_catalog"] == cells["body_catalog"] and target["sponsor_catalog"] == inv["sponsor_catalog"] == cells["sponsor_catalog"], "source roster mismatch")
    ensure(target["year_range"] == inv["year_range"] == cells["year_range"] and target["world_id"] == inv["world_id"] == cells["world_id"], "source clock/world mismatch")
    ensure(cells["columns"] == SOURCE_COLUMNS, "unexpected source status columns")
    ensure(len(cells["rows"]) == len(inv["body_catalog"]) * (inv["year_range"][1] - inv["year_range"][0] + 1), "incomplete source cells")
    ensure(len(set(inv["body_catalog"])) == len(inv["body_catalog"]) and len(set(inv["sponsor_catalog"])) == len(inv["sponsor_catalog"]), "duplicate roster")
    source_cells = {}
    for row in cells["rows"]:
        ensure(len(row) == len(SOURCE_COLUMNS) and all(v in (PRESENT, NONE, UNMODELED) for v in row[2:]), "invalid source status")
        ensure((row[0], row[1]) not in source_cells, "duplicate body-year")
        source_cells[(row[0], row[1])] = row
    assets = {r["project_id"]: r for r in inv["assets"]}
    by_body = defaultdict(list)
    broken = []
    for r in target["records"]:
        a = assets.get(r["project_id"])
        d = inv["start_decisions"].get(r["decision_reference"])
        if (not a or not d or d["project_id"] != r["project_id"] or d["sponsor"] != r["sponsor"]
                or any(a[k] != r[k] for k in ("body", "decision_reference", "sponsor"))):
            broken.append(r["record_id"])
        ensure(r["body"] in inv["body_catalog"] and r["sponsor"] in inv["sponsor_catalog"], "record outside roster")
        by_body[r["body"]].append(r)
    for (body,year), row in source_cells.items():
        for target_name, cell in zip(TARGETS,row[2:7]):
            if cell == PRESENT and not any(r["target"] == target_name and active(r,year) for r in by_body[body]):
                broken.append(f"{body}:{year}:{target_name}")
    ensure(not broken, f"missing source project/decision traces: {broken}")
    sites = {}
    inherited = cfg["inherited"]
    for body in inv["body_catalog"]:
        records = by_body[body]
        site = [r for r in records if r["target"] == TARGETS[0]]
        jobs = [r for r in records if r["kind"] == "JOBS_AND_CREW"]
        founder = [r for r in records if r["kind"] == "RESIDENT_PRESENCE"]
        # This campaign has one commissioned project per developed body.
        ensure(len(site) <= 1 and len(jobs) <= 1 and len(founder) <= 1, "source has overlapping project intervals")
        if not site:
            ensure(not jobs and not founder, "uncommissioned jobs or founder")
            continue
        site = site[0]
        ensure(site["end_year"] is None and D(site["capital_invested"]) > 0, "unexpected retired or zero-capital asset")
        job = jobs[0] if jobs else None
        if job:
            ensure(D(job["jobs"]) == D(job["capacity"]) * D(inherited["staff_per_capacity"]) and
                   D(job["staff_per_capacity"]) == D(inherited["staff_per_capacity"]), "inherited jobs changed")
            founding_year = job["start_year"] + inherited["resident_consecutive_years"] - 1
            qualifies = D(job["jobs"]) > D(inherited["resident_jobs_threshold"]) and active(job, founding_year)
            ensure(bool(founder) == qualifies, "source resident threshold discrepancy")
            if qualifies:
                ensure(founder[0]["start_year"] == founding_year and founder[0]["end_year"] == job["end_year"] and
                       D(founder[0]["jobs_threshold"]) == D(inherited["resident_jobs_threshold"]) and
                       founder[0]["qualifying_consecutive_years"] == inherited["resident_consecutive_years"], "inherited founding rule changed")
        else:
            ensure(not founder, "founding without operating jobs")
        sites[body] = (site, job, founder[0] if founder else None)
    ensure(len(sites) == len(assets), "surface sites differ from commissioned assets")
    # Real source record, then inject unknown fields at dataset and record boundary.
    clean = target["records"][0]
    validate_record(clean)
    rejections = 0
    for invalid, validate in ((dict(clean, injected_hidden_truth="TEST_ONLY"), validate_record),
                              (dict(target, injected_hidden_truth="TEST_ONLY"), validate_dataset)):
        try:
            validate(invalid)
        except ValueError:
            rejections += 1
        else:
            raise ValueError("injected hidden field accepted")
    return dict(bodies=inv["body_catalog"], sponsors=inv["sponsor_catalog"], years=inv["year_range"], world=inv["world_id"],
                sites=sites, cells=source_cells, target=target, input_files=[describe(p) for p in files], source_identity=old_identity["run_identity_sha256"],
                source_records=len(target["records"]), trace_missing=broken, hidden_clean=2, hidden_rejected=rejections)

def canon_registry(db, cfg):
    with sqlite3.connect(db.as_uri() + "?mode=ro&immutable=1", uri=True) as c:
        rows = c.execute("SELECT system,body_or_network,bio_residents,bio_status FROM body_zone_census ORDER BY system,body_or_network,row_id").fetchall()
    amounts = defaultdict(D)
    statuses = defaultdict(set)
    for system, body, value, source_status in rows:
        ensure(value is not None, "canon biological value missing")
        amounts[(system, body)] += D(str(value))
        statuses[(system, body)].add(source_status)
    exact = {}
    full = defaultdict(D)
    for (system, body), pop in amounts.items():
        full[system] += pop
        if system not in cfg["canon"]["outside_model_systems"]:
            key = normalize(body)
            ensure(key not in exact, "ambiguous canon body key")
            exact[key] = (system, body, pop, ";".join(sorted(statuses[(system, body)])))
    return exact, full

def equilibrium(v):
    # Approved slope is one. Use the general quadratic for transparent behavior.
    b, d, a, s = (v[k] for k in ("base_birth_rate", "base_death_rate", "death_crowding_slope", "birth_crowding_slope"))
    if s == 1:
        r = Fraction(b - d) / Fraction(d + a)
        return str(r), D(r.numerator) / D(r.denominator)
    A, B, C = (d + a) * s, d * s + d + a - b, d - b
    r = (-B + (B*B - 4*A*C).sqrt()) / (2*A)
    return num(r), r

def demographic_step(stock, founders, K, jobs, v, quantum):
    p = stock + founders
    if p:
        ensure(K > 0, "population without habitat capacity")
        density = p / K
        birth_rate = v["base_birth_rate"] / (1 + v["birth_crowding_slope"] * density)
        death_rate = v["base_death_rate"] + v["death_crowding_slope"] * density / (1 + density)
        births = (p * birth_rate).quantize(quantum)
        deaths = (p * death_rate).quantize(quantum)
    else:
        births = deaths = D(0)
    post = p + births - deaths
    departures = ((post - jobs) * v["leaving_share"]).quantize(quantum) if post > jobs else D(0)
    end = post - departures
    ensure(end >= 0 and births >= 0 and deaths >= 0 and departures >= 0, "invalid demographic stock/flow")
    ensure(end - stock == founders + births - deaths - departures, "nonzero exact stock residual")
    return end, births, deaths, departures

def comparison(src, last, canon, cfg):
    exact, full = canon
    by_system = defaultdict(lambda: [D(0), D(0), 0])
    comparison_rows = []
    unmatched = cfg["canon"]["unmatched_label"]
    for body in src["bodies"]:
        model = last[body]
        hit = exact.get(normalize(body))
        if hit:
            system, label, pop, source_status = hit
            ratio = num(model / pop) if pop else None
            by_system[system][0] += model
            by_system[system][1] += pop
            by_system[system][2] += 1
        else:
            system, label, pop, ratio, source_status = unmatched, None, None, None, "NO_INDEPENDENT_CANON_FIGURE"
            by_system[system][0] += model
            by_system[system][2] += 1
        note = cfg["canon"]["shared_body_notes"].get(body, "")
        comparison_rows.append([body, system, num(model), label, None if pop is None else num(pop), ratio, source_status, note])
    system_rows = []
    for system in sorted(set(full) | set(by_system)):
        m, c, n = by_system[system]
        comparable = system != unmatched and n > 0
        system_rows.append([system, n, num(m) if n else None, num(c) if comparable else None,
                            num(m/c) if comparable and c else None, num(full[system]) if system in full else None])
    matched_model = sum((D(r[2]) for r in comparison_rows if r[4] is not None), D(0))
    matched_canon = sum((D(r[4]) for r in comparison_rows if r[4] is not None), D(0))
    return comparison_rows, system_rows, dict(matched_model=num(matched_model), matched_canon=num(matched_canon),
        matched_ratio=num(matched_model/matched_canon), matched_bodies=sum(r[4] is not None for r in comparison_rows),
        unmatched_bodies=[r[0] for r in comparison_rows if r[4] is None],
        full_offworld_canon=num(sum((x for k,x in full.items() if k not in cfg["canon"]["outside_model_systems"][:1]), D(0))))

def case(name, source_name, src, cfg, raw_values, canon, common_identity, quantum):
    start_time = time.monotonic()
    v = {k:D(x) for k,x in raw_values.items()}
    ensure(all(x >= 0 for x in v.values()) and v["housing_capacity_per_capital"] > 0 and v["leaving_share"] <= 1, "invalid authored settings")
    out = HERE / name / "settlement"
    out.mkdir(exist_ok=True,parents=True)
    cols = COLUMNS
    yearly = defaultdict(lambda: defaultdict(D))
    counts = {k:Counter() for k in ("RESIDENT_PRESENCE", "RESIDENT_HEADCOUNT", "BASE_JOBS", "SERVICE_JOBS", "HOUSING_CAPACITY",
                                  "REQUIRED_IMPORTS", "DEPARTURES", "FOUNDING", "POPULATIONS", "INCOME_GAP_MIGRATION", "COHORTS", "IMPORTS_DELIVERED")}
    rows, last, occupied, founded, missing = [], {}, [], [], []
    first, final = src["years"]
    occ_min = D(cfg["occupied_settlement_min_expected_residents"])
    for body in src["bodies"]:
        pop = D(cfg["initial_population"])
        sites, jobs, founders = src["sites"].get(body, ([], [], []))
        founded_year = None
        for year in range(first, final+1):
            old = src["cells"][(body, year)]
            base = sum((D(j["jobs"]) for j in jobs if active(j,year)),D(0))
            service = base * v["service_multiplier"]
            K = sum((D(site["capital_invested"]) for site in sites if active(site,year)),D(0))*v["housing_capacity_per_capital"]
            arrivals = D(0)
            if founders and founded_year is None and year == min(f["start_year"] for f in founders):
                ensure(founded_year is None and base > 0, "invalid or duplicate founding")
                arrivals = base * v["founding_residents_per_base_job"]
                founded_year = year
                founded.append(body)
            stock_before = pop
            pop, births, deaths, departures = demographic_step(pop, arrivals, K, base + service, v, quantum)
            imports = pop * v["required_import_tonnes_per_person_year"]
            occupancy = PRESENT if pop >= occ_min else NONE
            population_status = PRESENT if base > 0 or pop > 0 else NONE
            trace = next((site for site in sites if active(site,year)),None)
            if (population_status == PRESENT or K or arrivals or departures or imports) and not trace:
                missing.append((body, year))
            new = list(old)
            new[4], new[7], new[8] = population_status, occupancy, status(pop)
            new += [old[4], old[7], status(base), status(service), status(K), status(imports), status(departures), status(arrivals),
                    UNMODELED, UNMODELED, UNMODELED,
                    ";".join(site["project_id"] for site in sites if active(site,year)) if trace else None, ";".join(site["decision_reference"] for site in sites if active(site,year)) if trace else None,
                    ";".join(sorted({site["sponsor"] for site in sites if active(site,year)})) if trace else None, founded_year,
                    *map(num, (base,service,K,pop,births,deaths,arrivals,departures,imports,departures-arrivals))]
            ensure(len(new) == len(cols), "row schema mismatch")
            rows.append(new)
            for k in counts:
                counts[k][new[cols.index(k)]] += 1
            y = yearly[year]
            y["residents"] += pop
            y["settlements"] += int(occupancy == PRESENT)
            y["imports"] += imports
            y["founders"] += arrivals
            y["departures"] += departures
            y["births"] += births
            y["deaths"] += deaths
            y["base_jobs"] += base
            y["service_jobs"] += service
            if year == final:
                last[body] = pop
                if occupancy == PRESENT:
                    occupied.append(body)
    ensure(not missing, f"missing derived traces: {missing}")
    ensure(len(rows) == len(src["bodies"]) * (final-first+1), "incomplete output grid")
    ensure(all(sum(c.values()) == len(rows) for c in counts.values()), "incomplete status coverage")
    sums = {k:sum((y[k] for y in yearly.values()), D(0)) for k in ("imports", "founders", "departures", "births", "deaths")}
    residual = yearly[final]["residents"] - D(cfg["initial_population"])*len(src["bodies"]) - sums["founders"] - sums["births"] + sums["deaths"] + sums["departures"]
    ensure(residual == 0, f"nonzero aggregate stock residual: {residual}")
    identity = dict(common_identity, source_run=source_name, run=name, source_identity=src["source_identity"], source_files=src["input_files"], settings=raw_values)
    identity["run_identity_sha256"] = hashlib.sha256(json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    write_json(out/"identity.json", identity)
    dataset = dict(classification=cfg["classification"], run=name, run_identity_sha256=identity["run_identity_sha256"], world_id=src["world"],
                   body_catalog=src["bodies"], sponsor_catalog=src["sponsors"], year_range=src["years"], source_run=source_name, columns=cols, rows=rows)
    write_json(out/"body_year.json", dataset)
    write_csv(out/"body_year.csv", cols, rows)
    yearly_cols = ["year","residents","settlements","required_import_tonnes","founders_from_earth","departures_to_earth","births","deaths","base_jobs","service_jobs"]
    yearly_rows = [[year,*[num(yearly[year][k]) for k in ("residents","settlements","imports","founders","departures","births","deaths","base_jobs","service_jobs")]] for year in range(first,final+1)]
    write_csv(out/"yearly.csv", yearly_cols, yearly_rows)
    comp, systems, totals = comparison(src, last, canon, cfg)
    comp_cols = ["body","canon_system","model_2226_residents","canon_body","canon_2226_biological","ratio_model_to_canon","canon_status","note"]
    sys_cols = ["system","catalog_bodies_with_group","model_residents_in_group","canon_matched_bodies","matched_ratio","full_canon_system_biological"]
    write_csv(out/"canon_body.csv", comp_cols, comp)
    write_csv(out/"canon_system.csv", sys_cols, systems)
    peak_year = max(yearly, key=lambda yy: yearly[yy]["residents"])
    eq, eq_decimal = equilibrium(v)
    summary = dict(name=name, source_run=source_name, world=src["world"], identity=identity["run_identity_sha256"], settings=raw_values,
        bodies=len(src["bodies"]), sponsors=len(src["sponsors"]), cells=len(rows), source_records=src["source_records"],
        missing_trace=src["trace_missing"]+missing, hidden_clean=src["hidden_clean"], hidden_rejected=src["hidden_rejected"],
        years={str(y):num(yearly[y]["residents"]) for y in cfg["report_years"]}, peak=num(yearly[peak_year]["residents"]), peak_year=peak_year,
        settlements_2226=len(occupied), occupied_bodies=occupied, ever_founded=len(founded), founded_bodies=founded,
        imports_2226=num(yearly[final]["imports"]), total_imports=num(sums["imports"]), earth_outflow=num(sums["founders"]),
        earth_return=num(sums["departures"]), earth_net=num(sums["departures"]-sums["founders"]), births=num(sums["births"]), deaths=num(sums["deaths"]),
        residual=num(residual), statuses={k:dict(c) for k,c in counts.items()}, canon=totals, equilibrium_density_exact=eq,
        equilibrium_capacity_percent=num(eq_decimal*100), runtime_seconds=time.monotonic()-start_time)
    write_json(out/"summary.json", summary)
    report = [f"# {name} — settlement layer V1", "", f"World: {src['world']}. Step 4 run {source_name}; no re-simulation or economic feedback.",
              f"Settings SHA256: {common_identity['settings_sha256']}; run identity: {identity['run_identity_sha256']}.",
              "", "## Settings and formulas", "", *[f"- {k}: {x} ({cfg['basis'][k]})" for k,x in raw_values.items()],
              f"- Inherited: {cfg['inherited']}.", f"- Initial stock {cfg['initial_population']}; occupied threshold {occ_min}; annual flow precision {cfg['flow_decimal_places']} decimal places.",
              f"- Density x = pre-demographic residents / commissioned housing capacity, dimensionless. Births/resident/year = {v['base_birth_rate']} / (1 + {v['birth_crowding_slope']} × x). Deaths/resident/year = {v['base_death_rate']} + {v['death_crowding_slope']} × x / (1 + x).",
              f"- Births equal deaths at x = {eq} ({eq_decimal*100:.6f}% of capacity), before departures. Both flows use the same pre-demographic stock including founders. Carrying capacity is nominal; no clamp.",
              "", "## Result", "",
              f"Residents at {', '.join(str(y) for y in cfg['report_years'])}: {', '.join(f'{D(summary['years'][str(y)]):.3f}' for y in cfg['report_years'])}. Peak {D(summary['peak']):.3f} in {peak_year}.",
              f"Occupied settlements in {final}: {len(occupied)} ({', '.join(occupied) or 'none'}). Ever founded: {len(founded)}. Fractional resident stocks retained even below occupancy definition.",
              f"Earth founder outflow {D(summary['earth_outflow']):.6f}; returns {D(summary['earth_return']):.6f}; births {D(summary['births']):.6f}; deaths {D(summary['deaths']):.6f}; exact stock residual {residual}.",
              f"Total required imports {D(summary['total_imports']):.3f} tonnes; in {final}, {D(summary['imports_2226']):.3f} tonnes/year. Nothing binds on these requirements. Nothing is delivered or charged.",
              f"Source traces checked {src['source_records']}; derived body-year cells {len(rows)}; missing traces {len(missing)}. Hidden-field test: {src['hidden_clean']} clean accepted, {src['hidden_rejected']} injected rejected.",
              "", "## 2226 canon comparison (biological residents, never tuned)", "",
              "Exact normalized body names only. Shared networks are not apportioned. Full system figures include separately authored network zones; unmatched body model counts are kept separate. Earth is not simulated here; the legacy Earth row is superseded by later amendments.",
              "", "| Body | Model residents | Canon residents | Model/canon | Note |", "|---|---:|---:|---:|---|"]
    for body,system,model,label,can,ratio,st,note in comp:
        report.append(f"| {body} | {D(model):.6f} | {D(can):.3f} | {D(ratio):.9g} | {note or st} |" if can is not None else f"| {body} | {D(model):.6f} | — | — | {note or st} |")
    report += ["", "| System | Model (matched or unmatched group) | Canon matched | Ratio | Full canon |", "|---|---:|---:|---:|---:|"]
    show = lambda x: "—" if x is None else f"{D(x):.3f}"
    for system,n,m,c,r,full in systems:
        report.append(f"| {system} | {show(m)} | {show(c)} | {'—' if r is None else format(D(r),'.9g')} | {show(full)} |")
    report += ["", f"Matched body count: {totals['matched_bodies']}. Matched model {D(totals['matched_model']):.6f}, matched canon {D(totals['matched_canon']):.3f}, ratio {D(totals['matched_ratio']):.9g}.",
               "Income-gap migration, ships, cohorts, local institutions and imports delivered: NOT_MODELED."]
    (out/"REPORT.md").write_text("\n".join(report)+"\n")
    print(f"{name}: residents={yearly[final]['residents']:.6f}; occupied={len(occupied)}; imports={sums['imports']:.3f}; {summary['runtime_seconds']:.2f}s", flush=True)
    return summary, yearly_cols, yearly_rows

def lookup(run, body, year, cfg):
    data = read(HERE/run/"body_year.json")
    body = body.upper()
    first,last = data["year_range"]
    ensure(body in data["body_catalog"] and first <= year <= last, "outside catalog or clock")
    index = data["body_catalog"].index(body)*(last-first+1)+year-first
    row = dict(zip(data["columns"], data["rows"][index]))
    ensure((row["body"], row["year"]) == (body,year), "lookup index mismatch")
    original = read((HERE/cfg["inputs"]["step4"]/data["source_run"]/"targets.json").resolve())
    validate_dataset(original)
    targets = {t:{"status":row[t],"records":[r for r in original["records"] if r["body"]==body and r["target"]==t and active(r,year) and r["kind"]!="RESIDENT_PRESENCE"]} for t in TARGETS}
    if row["RESIDENT_HEADCOUNT"] == PRESENT:
        targets["POPULATIONS"]["records"].append(dict(kind="DERIVED_RESIDENT_STOCK",body=body,year=year,start_year=row["founding_year"],end_year=None,
            project_id=row["project_id"],decision_reference=row["decision_reference"],sponsor=row["sponsor"],resident_headcount=row["resident_headcount"],
            service_jobs=row["service_jobs"],housing_capacity=row["housing_capacity"],required_import_tonnes=row["required_import_tonnes"],departures_to_earth=row["departures_to_earth"]))
    return dict(world_id=data["world_id"],run=run,body=body,year=year,targets=targets,settlement=row)

def main(cfg):
    started = time.monotonic()
    getcontext().prec = cfg["decimal_working_precision"]
    getcontext().rounding = cfg["rounding"]
    quantum = D(1).scaleb(-cfg["flow_decimal_places"])
    db = REPO/cfg["inputs"]["database"]
    before = sha(db)
    ensure(before == cfg["expected_database_sha256"], "database hash mismatch before")
    ensure(git("rev-parse","HEAD") == cfg["source_commit"] or git("merge-base","--is-ancestor",cfg["source_commit"],"HEAD") == "", "source commit unavailable")
    paths = {k:(HERE/v).resolve() for k,v in cfg["inputs"].items() if k not in ("step4","database","canon_amendment")}
    paths["canon_amendment"] = REPO/cfg["inputs"]["canon_amendment"]
    for p in paths.values():
        committed(p,cfg["source_commit"])
    inherited = read(paths["place_settings"])["populations"]
    ensure(all(inherited[k] == cfg["inherited"][k] for k in ("staff_per_capacity","resident_jobs_threshold","resident_consecutive_years")), "Step 3 settings mismatch")
    control = read(paths["original_control"])["control_sha256"]
    ensure(control == read(paths["baseline_control"])["route1_hash"] == cfg["expected_control_sha256"], "control hash discrepancy")
    inputs = [describe(p) for p in [CFG, Path(__file__).resolve(), HERE/"test_settlements.py",db,*paths.values()]]
    identity = dict(source_commit=cfg["source_commit"],settings_sha256=sha(CFG),control_sha256=control,database_sha256=before,
                    control_report_file_sha256=sha(paths["original_control"]),
                    control_verification="Recorded control digest checked against both original pinned reports and each Step 4 run; no saved stable projected payload; no replay",
                    common_input_files=inputs,no_economic_feedback=True)
    canon = canon_registry(db,cfg)
    summaries, combined = [], []
    root = (HERE/cfg["inputs"]["step4"]).resolve()
    clock_roster = None
    for source_name in cfg["baseline_runs"]:
        src = load_source(root/source_name,cfg,identity)
        this_roster = (src["bodies"],src["sponsors"],src["years"],src["world"])
        ensure(clock_roster is None or this_roster == clock_roster, "case roster mismatch")
        clock_roster = this_roster
        cases = [(source_name,dict(cfg["values"]))]
        if source_name in cfg["sweep_runs"]:
            for key in cfg["sweep_parameters"]:
                for label,factor in cfg["sweep_factors"].items():
                    vals = dict(cfg["values"])
                    vals[key] = num(D(vals[key])*D(factor))
                    cases.append((f"{source_name}_{key}_{label}",vals))
        for name,values in cases:
            summary,yearcols,yearrows = case(name,source_name,src,cfg,values,canon,identity,quantum)
            summaries.append(summary)
            combined.extend([[name,*r] for r in yearrows])
        inputs.extend(src["input_files"])
    after = sha(db)
    ensure(after == before, "database changed")
    write_csv(HERE/"yearly_totals.csv",["run",*yearcols],combined)
    by_name = {s["name"]:s for s in summaries}
    sweeps = []
    final = str(clock_roster[2][1])
    for r in summaries:
        if r["name"] != r["source_run"]:
            b = by_name[r["source_run"]]
            delta = D(r["years"][final])-D(b["years"][final])
            sweeps.append([r["name"],r["source_run"],r["years"][final],num(delta),r["settlements_2226"],r["settlements_2226"]-b["settlements_2226"]])
    write_csv(HERE/"sweeps.csv",["run","source_run","residents_2226","delta_residents","settlements_2226","delta_settlements"],sweeps)
    summary = dict(identity=identity,database_sha256_before=before,database_sha256_after=after,case_count=len(summaries),runs=summaries,sweeps=sweeps,
                   runtime_seconds=time.monotonic()-started)
    write_json(HERE/"results.json",summary)
    lines = ["# Step 5 — settlement layer V1", "", f"World {clock_roster[3]}; {len(clock_roster[0])} bodies, {len(clock_roster[1])} sponsors, {clock_roster[2][0]}–{clock_roster[2][1]}.",
             "Four baselines and sixteen single-setting sweeps. All derived from retained Step 4 output; no economy feedback, no re-simulation, no lifecycle code touched.",
             f"Settings SHA256: {identity['settings_sha256']}. Source commit {cfg['source_commit']}.", "",
             "## Approved placeholder settings", "", *[f"- {k}: {v} — {cfg['basis'][k]}" for k,v in cfg["values"].items()],
             f"- Inherited: {cfg['inherited']}.", f"- Initial residents {cfg['initial_population']}; occupancy threshold {cfg['occupied_settlement_min_expected_residents']} expected resident; sweep factors {cfg['sweep_factors']}.",
             f"- Numerical representation: annual demographic flows rounded to {cfg['flow_decimal_places']} decimal places ({cfg['rounding']}); exact stock residual checks, not tolerances.",
             "", f"Birth rate = {cfg['values']['base_birth_rate']} / (1 + {cfg['values']['birth_crowding_slope']} × x) births/resident/year; death rate = {cfg['values']['base_death_rate']} + {cfg['values']['death_crowding_slope']} × x/(1 + x) deaths/resident/year; x = resident stock including founders / housing capacity, dimensionless. Baseline equality at {summaries[0]['equilibrium_density_exact']} of capacity before departures. Sweep equality ratios in individual reports. No clamp.", "",
             "## Baselines", "", f"| Run | {' | '.join(map(str,cfg['report_years']))} | Peak (year) | Occupied {final} | Total import requirement (tonnes) |", "|---|---:|---:|---:|---:|---:|---:|"]
    for n in cfg["baseline_runs"]:
        r = by_name[n]
        lines.append(f"| {n} | {' | '.join(format(D(r['years'][str(y)]),'.3f') for y in cfg['report_years'])} | {D(r['peak']):.3f} ({r['peak_year']}) | {r['settlements_2226']} | {D(r['total_imports']):.3f} |")
    lines += ["", "Nothing binds on imports; nothing is delivered, charged or modeled as shipped.", "", "## 2226 canon comparison", "",
              "| Run | Model (all) | Matched model | Matched canon | Matched ratio | Full offworld canon (including Earth Orbit) |", "|---|---:|---:|---:|---:|---:|"]
    for n in cfg["baseline_runs"]:
        r = by_name[n]
        c = r["canon"]
        lines.append(f"| {n} | {D(r['years'][final]):.3f} | {D(c['matched_model']):.3f} | {D(c['matched_canon']):.3f} | {D(c['matched_ratio']):.9g} | {D(c['full_offworld_canon']):.3f} |")
    lines += ["", "Each of the twenty case REPORT.md files prints all body comparisons, system totals and detailed settings. Shared/free-space canon figures are not allocated to natural bodies. Missing figures are not zero.", "",
              "## Sweeps", "", "| Case | Residents 2226 | Difference | Settlements | Difference |", "|---|---:|---:|---:|---:|"]
    for n,src,p,d,k,dk in sweeps:
        lines.append(f"| {n} | {D(p):.3f} | {D(d):+.3f} | {k} | {dk:+d} |")
    lines += ["", "## Checks", "", f"- Original control reported digest: {control}. Original report file SHA256: {identity['control_report_file_sha256']}. The saved digest matches the pinned reports and Step 4 identities; original stable hash projection was not saved, so no independent recomputation (no replay).",
              f"- Database before: {before}. After: {after}.", f"- Cells per case: {summaries[0]['cells']}. Missing traces across cases: {sum(len(r['missing_trace']) for r in summaries)}.",
              f"- Expected-stock residuals: {[r['residual'] for r in summaries]}.", f"- Hidden-field injections rejected: {sum(r['hidden_rejected'] for r in summaries)}; clean views accepted: {sum(r['hidden_clean'] for r in summaries)}.",
              "- Crew/job source retains Step 3 commissioning-to-last-sale intervals (not measured people or guaranteed uninterrupted work). Some capital includes operating float; calculated capacity is not verified housing.",
              "- Earth population itself is not rerun; signed expected-person transfers are recorded. No income-gap migration, ships, cohorts, local institutions or delivered imports."]
    (HERE/"RESULTS.md").write_text("\n".join(lines)+"\n")
    outputs = sorted(p for p in HERE.rglob("*") if p.is_file() and p not in (CFG,Path(__file__).resolve(), HERE/"test_settlements.py") and p.name not in ("REPRODUCE.md","manifest.json","run.log","launch.log","test.log"))
    manifest = {"inputs":{r["path"]:r for r in inputs},"outputs":[dict(path=str(p.relative_to(HERE)),bytes=p.stat().st_size,sha256=sha(p),commit_raw=p.stat().st_size<=cfg["raw_file_limit_bytes"]) for p in outputs]}
    packages = {}
    for package in ("numpy","numba","spiceypy"):
        try: packages[package]=importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError: packages[package]="not installed"
    repro = ["# Reproduce Step 5", "", f"Source commit: {cfg['source_commit']}. Run on PR 427 branch from the settlement folder. No environment changes; no replay.",
             f"Python executable used: {sys.executable}; Python {platform.python_version()}; SQLite {sqlite3.sqlite_version}; Decimal context precision {cfg['decimal_working_precision']}, flow quantum 1e-{cfg['flow_decimal_places']}, rounding {cfg['rounding']}.",
             f"Third-party packages used: none. Existing VM package versions (not imported): {packages}.", "",
             "Commands in order (from repository root; use the existing VM Python executable):", "",
             f"1. sha256sum {cfg['inputs']['database']}", f"2. nohup {sys.executable} -B {Path(__file__).relative_to(REPO)} run > {Path(__file__).relative_to(REPO).parent}/run.log 2>&1 & (wait until COMPLETE)",
             f"3. {sys.executable} -B {Path(__file__).relative_to(REPO)} lookup {cfg['baseline_runs'][0]} {clock_roster[0][0]} {clock_roster[2][0]}",
             f"4. {sys.executable} -B {Path(__file__).relative_to(REPO).parent}/test_settlements.py", f"5. sha256sum {cfg['inputs']['database']}", "",
             f"Elapsed derivation time: {summary['runtime_seconds']:.6f} seconds, before manifest/report metadata. Each run's time is in its summary.json.",
             "", "## Inputs", "", "| Path | Bytes | SHA256 | Tracked at run |","|---|---:|---|---|"]
    for p,r in manifest["inputs"].items():
        repro.append(f"| {p} | {r['bytes']} | {r['sha256']} | {r['tracked']} |")
    repro += ["", "Database is read-only and excluded from this commit. Any tracked=False source is explicitly listed above, including its size and hash; new code and settings become tracked in this commit.",
              "", "## Outputs", "", "| Path | Bytes | SHA256 | Raw committed |","|---|---:|---|---|"]
    for r in manifest["outputs"]:
        repro.append(f"| {r['path']} | {r['bytes']} | {r['sha256']} | {r['commit_raw']} |")
    repro += ["", "manifest.json also records the hash of this REPRODUCE.md; a manifest cannot include its own hash. Operational console logs are not required to reproduce the results and are not committed."]
    (HERE/"REPRODUCE.md").write_text("\n".join(repro)+"\n")
    p=HERE/"REPRODUCE.md"
    manifest["outputs"].append(dict(path=p.name,bytes=p.stat().st_size,sha256=sha(p),commit_raw=True))
    write_json(HERE/"manifest.json",manifest)
    print("COMPLETE", len(summaries), "cases", "elapsed", time.monotonic()-started, flush=True)

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest="action",required=True)
    sub.add_parser("run")
    look=sub.add_parser("lookup")
    look.add_argument("run")
    look.add_argument("body")
    look.add_argument("year",type=int)
    args=parser.parse_args()
    cfg=read(CFG)
    if args.action=="run": main(cfg)
    else: print(json.dumps(lookup(args.run,args.body,args.year,cfg),indent=2))

