"""Read-only world-side study projection and sponsor-side economic choice.

The prior paid A1 review remains the gate; this adds categorical family findings
to delivered A1 reviews only. No world rows or numerical truth enter the view.
"""
from decimal import Decimal as D
from hashlib import sha256
import json

import psycopg

VIEW_FIELDS = frozenset(("body", "sponsor", "year", "study_receipt",
                        "observation_id", "families_found"))


def select_family(view, table):
    if set(view) != VIEW_FIELDS:
        raise ValueError("study sponsor view schema violation")
    found = view["families_found"]
    if (not isinstance(found, list) or any(type(f) is not str for f in found)
            or len(found) != len(set(found)) or not set(found) <= set(table)):
        raise ValueError("invalid categorical study finding")
    if (any(not isinstance(view[k], str) or not view[k]
            for k in ("body", "sponsor", "study_receipt", "observation_id"))
            or type(view["year"]) is not int):
        raise ValueError("invalid paid study provenance")
    # max preserves first tie in the authored JSON table, not alphabetic order.
    def margin(f):
        row = table[f]
        return (D(row["unit_sale_price"]) - D(row["unit_opex"])) * D(row["quantity_per_operation"])
    return max((f for f in table if f in found), key=margin, default=None)


class StudyWorld:
    def __init__(self, config, bodies):
        self.config = config
        self.connection = psycopg.connect(service="runtime")
        self.connection.read_only = True
        self.connection.isolation_level = psycopg.IsolationLevel.REPEATABLE_READ
        if self.connection.execute("SHOW transaction_read_only").fetchone()[0] != "on":
            raise RuntimeError("world connection is not read-only")
        rows = self.connection.execute("""
            SELECT r.scenario_id::text, b.semantic_key, r.generator_output_sha256
            FROM wa_world.realization r JOIN wa_geo.body b ON b.body_id=r.body_id
            WHERE r.world_seed_lexeme=%s ORDER BY b.semantic_key
            """, (config["world_id"],)).fetchall()
        ids = {r[0] for r in rows}
        if len(ids) != 1 or len(rows) != len(bodies) or {r[1] for r in rows} != set(bodies):
            raise ValueError("world identity or catalog mismatch")
        self.scenario_id = ids.pop()
        self.identity = dict(world_id=config["world_id"], world_scenario_id=self.scenario_id,
            world_realization_digest=sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest())
        mapping = config["world_family_to_price_family"]
        if set(mapping.values()) != set(config["material_families"]) or len(mapping) != len(set(mapping.values())):
            raise ValueError("world-family/price-table mismatch")

    def observe(self, study):
        if study["stage"] != "A1" or study["result"] == "NO_RESULT" or not study["observation_id"]:
            raise ValueError("a family finding requires a completed A1 observation")
        # Trusted world side: constrain the read to this one studied body and
        # the authored realization. Only categorical findings cross to sponsor.
        rows = self.connection.execute("""
            SELECT h.property_code,h.value_state,h.unit_key,h.numeric_value
            FROM wa_world.realization r JOIN wa_geo.body b ON b.body_id=r.body_id
            JOIN wa_world.hidden_state h ON h.world_id=r.world_id AND h.body_id=r.body_id
            WHERE r.scenario_id=%s AND b.semantic_key=%s AND h.location_id IS NULL
              AND h.property_code LIKE 'GEN_MATERIAL_FAMILY_%%_PRESENT'
            """, (self.scenario_id, study["body"])).fetchall()
        mapping = self.config["world_family_to_price_family"]
        codes = {"GEN_MATERIAL_FAMILY_"+key+"_PRESENT": val for key,val in mapping.items()}
        if (len(rows) != len(codes) or {r[0] for r in rows} != set(codes)
                or any(state != "KNOWN" or unit != "GEN_FRACTION_V1" or val not in (D(0),D(1))
                       for _,state,unit,val in rows)):
            raise ValueError("invalid family realization for studied body")
        found = {codes[code] for code,_,_,val in rows if val == D(1)}
        return dict(body=study["body"], sponsor=study["sponsor"], year=study["year"],
                    study_receipt=study["disbursement_id"], observation_id=study["observation_id"],
                    families_found=[f for f in self.config["material_families"] if f in found])

    def close(self):
        self.connection.rollback()
        self.connection.close()
