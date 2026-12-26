import csv
import json
import unittest
from pathlib import Path

from study import select_family, VIEW_FIELDS
from inventory import FIELDS, lookup

HERE=Path(__file__).resolve().parent
CONFIG=json.loads((HERE/"scenario.json").read_text())

class StudyViewTest(unittest.TestCase):
    def test_clean_and_injected_hidden_field(self):
        table=CONFIG["material_families"]
        view=dict(body="test-body",sponsor="test-actor",year=2026,study_receipt="test-receipt",
                  observation_id="test-observation",families_found=list(table))
        self.assertIn(select_family(view,table),view["families_found"])
        with self.assertRaises(ValueError):
            select_family(dict(view,hidden_world_resource="injected"),table)
        with self.assertRaises(ValueError):
            select_family(dict(view,families_found=[{"hidden_value":1}]),table)

    def test_margin_then_authored_order(self):
        # Synthetic unit-test fixtures, not run inputs.
        table={
            "Z":{"unit_sale_price":"4","unit_opex":"1","quantity_per_operation":"2"},
            "A":{"unit_sale_price":"5","unit_opex":"2","quantity_per_operation":"2"},
            "B":{"unit_sale_price":"9","unit_opex":"8","quantity_per_operation":"1"}}
        view=dict(body="test-body",sponsor="actor",year=2026,study_receipt="receipt",
                  observation_id="observation",families_found=["A","B","Z"])
        self.assertEqual(select_family(view,table),"Z")
        self.assertIsNone(select_family(dict(view,families_found=[]),table))

class RealOutputTest(unittest.TestCase):
    def test_exports(self):
        inventory=json.loads((HERE/"inventory.json").read_text())
        checks=json.loads((HERE/"checks.json").read_text())
        with (HERE/"inventory.csv").open() as f:
            csvrows=list(csv.DictReader(f))
        self.assertEqual(len(csvrows),len(inventory["assets"]))
        self.assertEqual(len(csvrows),checks["projects_reached_commissioning"])
        for a,b in zip(csvrows,inventory["assets"]):
            self.assertEqual(set(a),set(FIELDS))
            self.assertEqual(set(b),set(FIELDS))
            a["families_found"]=json.loads(a["families_found"])
            a["year_commissioned"]=int(a["year_commissioned"])
            self.assertEqual(a,b)
            self.assertIn(b["family_pursued"],b["families_found"])
            self.assertEqual(b["owner_type"],CONFIG["sponsor_owner_types"][b["sponsor"]])
            self.assertEqual(b["world_id"],CONFIG["world_id"])
            self.assertIn(b["decision_reference"],inventory["start_decisions"])
        for b in inventory["body_catalog"]:
            for year in range(inventory["year_range"][0],inventory["year_range"][1]+1):
                self.assertEqual(lookup(inventory,b,year),[r for r in inventory["assets"] if r["body"]==b and r["year_commissioned"]<=year])

    def test_study_provenance(self):
        inventory=json.loads((HERE/"inventory.json").read_text())
        observations={s["observation_id"]:s for s in inventory["study_family_findings"]}
        for s in observations.values():
            self.assertEqual(set(s),VIEW_FIELDS|{"preferred_family","review_result"})
            self.assertEqual(select_family({k:s[k] for k in VIEW_FIELDS},CONFIG["material_families"]),s["preferred_family"])
        for r in inventory["assets"]:
            observation=observations[r["family_study_observation"]]
            self.assertEqual(r["family_study_receipt"],observation["study_receipt"])
            self.assertEqual(r["families_found"],observation["families_found"])
            self.assertEqual(r["sponsor"],observation["sponsor"])
            self.assertEqual(r["body"],observation["body"])
            self.assertEqual(r["family_pursued"],observation["preferred_family"])

if __name__=="__main__":
    unittest.main()
