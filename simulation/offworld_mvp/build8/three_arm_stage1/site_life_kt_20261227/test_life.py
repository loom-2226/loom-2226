"""Regression checks on the six actual replay exports."""
import csv, json, unittest
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
from targets import TARGETS,status_rows,lookup

HERE=Path(__file__).resolve().parent
def read(p): return json.loads(p.read_text())
RESULT=read(HERE/"results.json")
CFG=read(HERE/"scenario.json")
PLACE=read(HERE/"place_settings.json")

class RealRuns(unittest.TestCase):
    def test_identity_and_control(self):
        import hashlib
        self.assertEqual(RESULT["authored_settings_sha256"],hashlib.sha256((HERE/"scenario.json").read_bytes()).hexdigest())
        self.assertEqual(RESULT["original_control_sha256"],PLACE["expected_control_sha256"])
        self.assertEqual(RESULT["db_before"],RESULT["db_after"])
        self.assertEqual(RESULT["db_after"],PLACE["expected_database_sha256"])
        self.assertEqual(RESULT["ceres_equivalence"]["transaction_counts"],[8798,8798])
        self.assertEqual(RESULT["ceres_equivalence"]["event_count"],290)
        self.assertIsNone(RESULT["ceres_equivalence"]["first_mismatch"])
        self.assertEqual([x["settings"] for x in RESULT["runs"]],CFG["site_life_runs"])

    def test_exact_short_lifetime_comparisons(self):
        original,changed=RESULT["runs"][:2]
        for key,value in original["baseline_comparison"].items():
            if key.endswith("differences"):self.assertEqual(value,[],key)
        for key in ("starts","body_starts","last_start_year","committed","returned","refilled","direct_company_returns","sales","crew","status_counts"):
            self.assertEqual(original[key],changed[key],key)
        a=HERE/original["name"];b=HERE/changed["name"]
        self.assertEqual(read(a/"inventory.json"),read(b/"inventory.json"))
        old={x["project_id"]:x for x in read(a/"site_lifecycle.json")}
        new={x["project_id"]:x for x in read(b/"site_lifecycle.json")}
        expected={pid for pid,x in old.items() if D(x["authored_recoverable"])!=D(CFG["material_families"][x["family"]]["quantity_per_operation"])*D(changed["settings"]["reserve_extractions"])}
        self.assertEqual({x["body"] for x in changed["reserve_differences"]},{old[pid]["body"] for pid in expected})
        for pid in old:
            self.assertEqual(old[pid]["sale_years"],new[pid]["sale_years"])
            if pid in expected:self.assertTrue(new[pid]["exhausted"])

    def test_real_exports_and_all_body_years(self):
        for run in RESULT["runs"]:
            with self.subTest(run=run["name"]):
                p=HERE/run["name"]
                inv=read(p/"inventory.json");data=read(p/"targets.json");tab=read(p/"body_year_status.json")
                ident=read(p/"input_identity.json")
                self.assertEqual(ident["run_identity_sha256"],run["identity"])
                self.assertEqual(len(tab["body_catalog"]),CFG["coverage"]["bodies"])
                self.assertEqual(len(tab["sponsor_catalog"]),CFG["coverage"]["sponsors"])
                self.assertEqual(tab["year_range"],[CFG["clock"]["start_year"],CFG["clock"]["end_year"]])
                cols,rows=status_rows(tab["body_catalog"],tab["year_range"],data["records"],data["orbital_missing_amount_from_year"],PLACE)
                self.assertEqual(tab["rows"],rows);self.assertEqual(tab["columns"],cols)
                self.assertEqual(len(rows),len(tab["body_catalog"])*(tab["year_range"][1]-tab["year_range"][0]+1))
                with (p/"body_year_status.csv").open() as f:
                    reader=csv.reader(f);self.assertEqual(next(reader),cols)
                    self.assertEqual(list(reader),[[str(v) for v in row] for row in rows])
                with (p/"targets.csv").open() as f:
                    reader=csv.DictReader(f);raw=list(reader);fields=reader.fieldnames
                    self.assertEqual(len(raw),len(data["records"]))
                    self.assertEqual(raw,[{k:"" if rec.get(k) is None else str(rec[k]) for k in fields} for rec in data["records"]])
                assets={a["project_id"]:a for a in inv["assets"]}
                for rec in data["records"]:
                    self.assertEqual(rec["decision_reference"],assets[rec["project_id"]]["decision_reference"])
                    self.assertEqual(rec["body"],assets[rec["project_id"]]["body"])
                for t in TARGETS:
                    actual=Counter(row[cols.index(t)] for row in rows)
                    self.assertEqual({k:actual[k] for k in ("PRESENT","NONE_HERE","NOT_MODELED")},run["status_counts"][t])
                for body in tab["body_catalog"]:
                    for year in tab["year_range"]:
                        cell=lookup(data,tab,body,year)
                        self.assertEqual(cell["body"],body);self.assertEqual(cell["year"],year)
                life=read(p/"site_lifecycle.json")
                self.assertEqual(sum(x["operating_in_final_year"] for x in life),run["operating_in_2226"])
                self.assertEqual(sum(x["kernel_status"]=="OPERATING" and x["commission_year"] is not None for x in life),run["open_sites"])
                self.assertEqual({x["body"] for x in life if x["exhausted"]},set(run["exhausted"]))
                for x in life:
                    if x["commission_year"] is not None:
                        self.assertEqual(D(x["authored_recoverable"])-D(x["quantity_extracted"]),D(x["remaining_authored_reserve"]))
                self.assertEqual(run["hidden_injections_rejected"],3)
                self.assertEqual(run["untraced_records"],[])

if __name__=="__main__":unittest.main()
