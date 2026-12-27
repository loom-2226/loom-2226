"""Independent ledger and export checks on all real Step 5 results."""
import csv
import json
from collections import defaultdict
from decimal import Decimal as D, getcontext
from pathlib import Path

from settlements import HERE, REPO, CFG, COLUMNS, PRESENT, NONE, UNMODELED, read, sha, lookup, demographic_step

def test():
    cfg = read(CFG)
    getcontext().prec=cfg["decimal_working_precision"]
    getcontext().rounding=cfg["rounding"]
    v={k:D(x) for k,x in cfg["values"].items()}
    unit=D(1).scaleb(-cfg["flow_decimal_places"])
    # At carrying capacity the approved vital rates are equal.
    p,b,d,l=demographic_step(D(1),D(0),D(1),D(1),v,unit)
    assert b==d and p==1 and l==0
    results=read(HERE/"results.json")
    baseline={r["name"]:r for r in results["runs"] if r["name"]==r["source_run"]}
    assert set(baseline)==set(cfg["baseline_runs"])
    assert len(results["runs"])==len(cfg["baseline_runs"])+len(cfg["sweep_runs"])*len(cfg["sweep_parameters"])*len(cfg["sweep_factors"])
    checked=0
    for run in results["runs"]:
        name=run["name"]; folder=HERE/name
        current=read(folder/"body_year.json")
        assert current["columns"]==COLUMNS
        assert len(current["rows"])==len(current["body_catalog"])*(current["year_range"][1]-current["year_range"][0]+1)==run["cells"]
        assert len(current["sponsor_catalog"])==run["sponsors"]
        settings={k:D(x) for k,x in run["settings"].items()}
        changed={k for k in settings if settings[k]!=v[k]}
        assert len(changed)==int(name!=run["source_run"])
        if changed:
            k=changed.pop()
            assert k in cfg["sweep_parameters"] and settings[k]/v[k] in map(D,cfg["sweep_factors"].values())
        initial=D(cfg["initial_population"])
        stocks=defaultdict(lambda:initial)
        capacities=defaultdict(D)
        founded=set()
        annual=defaultdict(lambda:defaultdict(D))
        with (folder/"body_year.csv").open(newline="") as f:
            reader=csv.reader(f)
            assert next(reader)==COLUMNS
            for raw in current["rows"]:
                line=next(reader)
                assert line==["" if x is None else str(x) for x in raw]
                r=dict(zip(COLUMNS,raw))
                body,year=r["body"],r["year"]
                prior=stocks[body]
                P,B,M,F,L,J,S,K,I=[D(r[k]) for k in ("resident_headcount","births","deaths","founders_from_earth","departures_to_earth","base_jobs","service_jobs","housing_capacity","required_import_tonnes")]
                assert P==prior+F+B-M-L
                assert D(r["earth_net_person_transfer"])==L-F
                assert S==J*settings["service_multiplier"] and I==P*settings["required_import_tonnes_per_person_year"]
                assert K>=capacities[body] and all(x>=0 for x in (P,B,M,F,L,J,S,K,I))
                if F:
                    assert body not in founded and F==J*settings["founding_residents_per_base_job"]
                    founded.add(body)
                assert r["RESIDENT_PRESENCE"]==(PRESENT if P>=D(cfg["occupied_settlement_min_expected_residents"]) else NONE)
                assert r["RESIDENT_HEADCOUNT"]==(PRESENT if P>0 else NONE)
                assert all(r[k]==UNMODELED for k in ("INCOME_GAP_MIGRATION","COHORTS","IMPORTS_DELIVERED","SHIPS","LOCAL_INSTITUTIONS"))
                if any(r[k]==PRESENT for k in ("POPULATIONS","BASE_JOBS","SERVICE_JOBS","HOUSING_CAPACITY","REQUIRED_IMPORTS","DEPARTURES","FOUNDING")):
                    assert r["project_id"] and r["decision_reference"] and r["sponsor"] in current["sponsor_catalog"]
                stocks[body]=P; capacities[body]=K
                y=annual[year]
                y["residents"]+=P
                y["settlements"]+=int(r["RESIDENT_PRESENCE"]==PRESENT)
                y["required_import_tonnes"]+=I
                y["founders_from_earth"]+=F
                y["departures_to_earth"]+=L
                y["births"]+=B
                y["deaths"]+=M
                y["base_jobs"]+=J
                y["service_jobs"]+=S
                checked+=1
            assert next(reader,None) is None
        with (folder/"yearly.csv").open(newline="") as f:
            for r in csv.DictReader(f):
                year=int(r.pop("year"))
                assert {k:D(x) for k,x in r.items()}==dict(annual[year])
        assert sum(stocks.values(),D(0))==D(run["years"][str(current["year_range"][1])])
        assert sum(x>=D(cfg["occupied_settlement_min_expected_residents"]) for x in stocks.values())==run["settlements_2226"]
        assert sum((y["required_import_tonnes"] for y in annual.values()),D(0))==D(run["total_imports"])
        assert not run["missing_trace"] and D(run["residual"])==0 and run["hidden_clean"]==run["hidden_rejected"]>0
        assert len(list(csv.DictReader((folder/"canon_body.csv").open())))==run["bodies"]
        # Exercise live lookup at an occupied body, or use an arbitrary catalog cell when none.
        body=next(iter(run["occupied_bodies"]),current["body_catalog"][0])
        found=lookup(name,body,current["year_range"][1],cfg)
        assert D(found["settlement"]["resident_headcount"])==stocks[body]
        assert found["settlement"]["RESIDENT_PRESENCE"]==(PRESENT if stocks[body]>=D(cfg["occupied_settlement_min_expected_residents"]) else NONE)
    manifest=read(HERE/"manifest.json")
    for r in manifest["inputs"].values():
        p=REPO/r["path"]
        assert p.stat().st_size==r["bytes"] and sha(p)==r["sha256"],r["path"]
    for r in manifest["outputs"]:
        p=HERE/r["path"]
        assert p.stat().st_size==r["bytes"] and sha(p)==r["sha256"],r["path"]
    assert sha(REPO/cfg["inputs"]["database"])==cfg["expected_database_sha256"]
    print(f"Verified {len(results['runs'])} cases, {checked} exact stock transitions and matching CSV/JSON rows; all input/output hashes, lookup cases, statuses and single-factor sweeps verified. Zero discrepancies.")

if __name__=="__main__":
    test()

