import unittest
from types import SimpleNamespace as N

from inventory import lookup, project_inventory


class InventoryTests(unittest.TestCase):
    def test_projection_and_empty_body(self):
        p = N(project="P", asset="A", body="CERES", sponsor="Sponsor",
              physical=[{"stage": "COMMISSIONED", "asset": "A"}])
        campaign = N(project_states={"P": p},
                     started=[{"project_id": "P", "year": 2040}],
                     bodies=["CERES", "MOON"], requesters=["Sponsor", "Other"])
        asset = N(id="A", kind=N(value="PRODUCTIVE"), project_id="P")
        event = N(id="evt-original", year=2040, actor_id="Sponsor", action=N(value="DEVELOP"),
                  result="DEVELOPMENT", inputs=("P",), parent_ids=("review-receipt",))
        k = N(development_resolution_records=[N(project_id="P", asset_id="A", year=2041,
                                               outcome=N(value="OPERATING"))],
              state=N(assets={"A": asset}, projects={"P": N(owners={"STATE:USA": 1})}),
              events=[event], agents={"Sponsor": N(history=["evt-original"])})
        result, checks = project_inventory(campaign, k, [2026, 2226])
        self.assertEqual(checks["assets"], checks["projects_reached_commissioning"])
        self.assertEqual(lookup(result, "CERES", 2040), [])
        self.assertEqual(lookup(result, "ceres", 2041)[0]["decision_reference"], "evt-original")
        self.assertEqual(lookup(result, "MOON", 2226), [])
        self.assertEqual(lookup(result, "CERES", 2226)[0]["owner"], "STATE:USA")
        self.assertEqual(checks["cumulative_by_year"][-1]["cumulative_assets"], 1)
        with self.assertRaises(ValueError):
            lookup(result, "UNKNOWN", 2041)
        with self.assertRaises(ValueError):
            lookup(result, "CERES", 2227)
        k.events = []
        result, checks = project_inventory(campaign, k, [2026, 2226])
        self.assertIsNone(result["assets"][0]["decision_reference"])
        self.assertEqual(len(checks["missing_decision_references"]), 1)


if __name__ == "__main__":
    unittest.main()
