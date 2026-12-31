"""Unit checks using the fresh exported replay, rather than a historical report."""
import csv
import json
import unittest
from pathlib import Path

from inventory import FIELDS, lookup


class ReplayOutputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = Path(__file__).resolve().parent
        cls.inventory = json.loads((directory / "inventory.json").read_text())
        cls.checks = json.loads((directory / "checks.json").read_text())
        with (directory / "inventory.csv").open(newline="") as f:
            cls.csv_rows = list(csv.DictReader(f))
        with (directory / "cumulative_by_year.csv").open(newline="") as f:
            cls.annual = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]

    def test_exports_match_exactly(self):
        rows = [{**r, "year_commissioned": int(r["year_commissioned"]),
                 "decision_reference": r["decision_reference"] or None}
                for r in self.csv_rows]
        self.assertEqual(rows, self.inventory["assets"])
        self.assertTrue(all(set(r) == set(FIELDS) for r in rows))
        self.assertEqual(self.annual, self.checks["cumulative_by_year"])
        self.assertEqual(len(rows), len({r["asset_id"] for r in rows}))
        self.assertEqual(len(rows), self.checks["projects_reached_commissioning"])
        self.assertEqual(len(rows), self.checks["kernel_productive_assets"])
        self.assertEqual(len(rows), self.checks["physical_commission_records"])

    def test_body_year_lookup_full_catalog(self):
        d = self.inventory
        self.assertEqual(len(set(d["body_catalog"])), self.checks["body_catalog_count"])
        self.assertEqual(len(set(d["sponsor_catalog"])), self.checks["sponsor_catalog_count"])
        self.assertEqual({r["sponsor"] for r in d["assets"]}, set(d["sponsor_catalog"]))
        self.assertEqual([r["year"] for r in self.annual],
                         list(range(d["year_range"][0], d["year_range"][1] + 1)))
        prior = 0
        for year in self.annual:
            assets = [a for body in d["body_catalog"] for a in lookup(d, body, year["year"])]
            self.assertEqual(len(assets), year["cumulative_assets"])
            self.assertEqual(len(assets) - prior, year["commissioned"])
            prior = len(assets)
        self.assertEqual(prior, len(d["assets"]))

    def test_real_start_event_references(self):
        d = self.inventory
        self.assertEqual(self.checks["missing_decision_references"], [])
        self.assertEqual(len(d["start_decisions"]), len(d["assets"]))
        for asset in d["assets"]:
            event = d["start_decisions"][asset["decision_reference"]]
            self.assertEqual(event["project_id"], asset["project_id"])
            self.assertEqual(event["sponsor"], asset["sponsor"])
            self.assertEqual(event["action"], "DEVELOP")
            self.assertEqual(event["result"], "DEVELOPMENT")
            self.assertLessEqual(event["year"], asset["year_commissioned"])


if __name__ == "__main__":
    unittest.main()
