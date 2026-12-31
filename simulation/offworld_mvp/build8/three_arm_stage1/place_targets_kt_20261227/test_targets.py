"""Verify exact exported status coverage, provenance and thresholds."""
import csv
import json
import unittest
from collections import Counter
from pathlib import Path
from decimal import Decimal as D
from targets import TARGETS,PRESENT,NONE_HERE,NOT_MODELED,lookup,orbital,population,validate_view

HERE=Path(__file__).resolve().parent
SETTINGS=json.loads((HERE/"settings.json").read_text())

class RulesTest(unittest.TestCase):
    def fixture(self):
        # Synthetic fixture, never a simulator input.
        family=next(iter(SETTINGS["surface"]["kind_by_family"]))
        owner_type=next(iter(SETTINGS["institutions"]["kind_by_owner_type"]))
        sale=dict(year=4,sale_transaction_ref="test-sale",quantity="2",
            quantity_unit="test-unit",sale_record_basis="test",destination_market="test-market",
            destination_location=None,destination_recorded=False,reference_flight_days="8",
            reference_quote_source="test-quote",reference_quote_year=1,reference_direction="test",reference_flight_days_status="RECORDED_OUTBOUND_REFERENCE",
            shipment_travel_days=None)
        return dict(body="test-body",project_id="test-project",decision_reference="test-decision",
            owner="test-owner",owner_type=owner_type,sponsor="test-sponsor",family_pursued=family,
            capital_invested="1",capital_unit="test-currency",capacity="5",capacity_basis="test",
            commission_year=1,sales=[sale])

    def test_hidden_field_and_strict_threshold(self):
        view=self.fixture()
        validate_view(view)
        with self.assertRaises(ValueError):validate_view(dict(view,hidden_world="injected"))
        with self.assertRaises(ValueError):validate_view(dict(view,sales=[dict(view["sales"][0],hidden_truth="injected")]))
        self.assertEqual(orbital(view,SETTINGS["orbital"],D("2")),(None,None))
        self.assertEqual(orbital(view,SETTINGS["orbital"],D("1"))[0]["start_year"],4)
        view["sales"][0]["quantity"]=None
        self.assertEqual(orbital(view,SETTINGS["orbital"],D("1")),(None,4))

    def test_residency_duration(self):
        view=self.fixture()
        cfg=dict(SETTINGS["populations"],resident_jobs_threshold="10",resident_consecutive_years=3)
        site=dict(operation_start_year=1,operation_end_year=4)
        equal=population(view,site,cfg,D("2"))
        self.assertEqual(len(equal),1)
        above=population(view,site,cfg,D("3"))
        self.assertEqual(len(above),2)
        self.assertEqual((above[1]["start_year"],above[1]["end_year"]),(3,4))
        self.assertIsNone(above[1]["resident_headcount"])

class RealOutputTest(unittest.TestCase):
    def test_exported_records_and_trace(self):
        d=json.loads((HERE/"targets.json").read_text())
        check=json.loads((HERE/"checks.json").read_text())
        source=json.loads((HERE.parent/SETTINGS["inputs"]["inventory"]).read_text())
        origins={r["project_id"]:r for r in source["assets"]}
        with (HERE/"targets.csv").open() as f:
            csvrows=list(csv.DictReader(f))
        self.assertEqual(len(csvrows),len(d["records"]))
        for row,r in zip(csvrows,d["records"]):
            self.assertEqual(row,{k:"" if r.get(k) is None else str(r[k]) for k in row})
            a=origins[r["project_id"]]
            self.assertEqual((r["body"],r["decision_reference"],r["owner"],r["sponsor"]),
                (a["body"],a["decision_reference"],a["owner"],a["sponsor"]))
        self.assertEqual(dict(Counter(r["target"] for r in d["records"])),check["record_counts"])

    def test_every_body_year_and_lookup(self):
        d=json.loads((HERE/"targets.json").read_text())
        table=json.loads((HERE/"body_year_status.json").read_text())
        check=json.loads((HERE/"checks.json").read_text())
        with (HERE/"body_year_status.csv").open() as f:rows=list(csv.reader(f))
        self.assertEqual(rows[0],table["columns"])
        self.assertEqual(rows[1:],[[str(x) for x in r] for r in table["rows"]])
        expected=[(b,y) for b in d["body_catalog"] for y in range(d["year_range"][0],d["year_range"][1]+1)]
        self.assertEqual([(r[0],r[1]) for r in table["rows"]],expected)
        counts={t:Counter() for t in TARGETS}
        by_body={b:[] for b in d["body_catalog"]}
        for r in d["records"]:by_body[r["body"]].append(r)
        for body,year in expected:
            result=lookup(d,table,body,year)
            for t in TARGETS:
                actual=result["targets"][t]
                expected_records=[r for r in by_body[body] if r["target"]==t and
                    r["start_year"]<=year and (r["end_year"] is None or year<=r["end_year"])]
                self.assertEqual(actual["records"],expected_records)
                missing=d["orbital_missing_amount_from_year"]
                expected_status=PRESENT if expected_records else NOT_MODELED if (
                    t==TARGETS[1] and body in missing and year>=missing[body]) else NONE_HERE
                self.assertEqual(actual["status"],expected_status)
                counts[t][actual["status"]]+=1
        for t in TARGETS:
            self.assertEqual({k:counts[t][k] for k in (PRESENT,NONE_HERE,NOT_MODELED)},check["status_counts"][t])

if __name__=="__main__":unittest.main()
