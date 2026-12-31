"""PR427 Step 2: original pinned case with study families and authored ownership."""
import hashlib
import io
import json
import os
import subprocess
import sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
BASE=HERE.parent/"moon_price_precedence_kt_20261023"
PIN="1a0370157843c78ab65ccfc1b70f368112be5007"
SCRATCH=HERE/"replay_artifacts"
DB=ROOT/"data/LOOM_2226.sqlite3"
os.chdir(ROOT)
sys.dont_write_bytecode=True
SCRATCH.mkdir(exist_ok=True)
os.environ["TMPDIR"]=str(SCRATCH)
sys.path[:0]=[str(ROOT),str(ROOT/"src"),str(ROOT/"simulation/offworld_mvp/phase3b/kernel")]

def git(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args])

def pinned(path):
    return git("show",f"{PIN}:{path.relative_to(ROOT)}")

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def digest(obj):
    return sha(json.dumps(obj,sort_keys=True,separators=(",",":")).encode())

# The baseline's three pre-existing dirty files are read from local pinned
# Git objects, not overwritten. No checkout, downloads or existing writes.
changed=git("diff","--name-only","--diff-filter=MD",PIN).decode().splitlines()
pinned_reads={ROOT/name:pinned(ROOT/name) for name in changed}
original_open=Path.open

def protected_open(self,mode="r",buffering=-1,encoding=None,errors=None,newline=None):
    path=self.resolve()
    if any(c in mode for c in "wax+"):
        if not path.is_relative_to(HERE):
            raise RuntimeError(f"Blocked original-tree write: {path}")
    elif path in pinned_reads:
        raw=pinned_reads[path]
        return io.BytesIO(raw) if "b" in mode else io.TextIOWrapper(
            io.BytesIO(raw),encoding=encoding or "utf-8",errors=errors,newline=newline)
    return original_open(path,mode,buffering,encoding,errors,newline)

def write_guard(event,args):
    if event=="open":
        path,_,flags=args
        if not isinstance(path,int) and flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):
            if Path(os.fsdecode(path)).resolve()!=Path(os.devnull) and not Path(os.fsdecode(path)).resolve().is_relative_to(HERE):
                raise RuntimeError(f"Blocked original-tree write: {path}")

sys.addaudithook(write_guard)
Path.open=protected_open

import run_multi_project as m
import run_sweep as s
from study import StudyWorld
from inventory import lookup,project_inventory,write_exports
from verify_output import check_replay
from simulation.offworld_mvp.build8.return_routing import DESTINATIONS
from simulation.offworld_mvp.build8.route1_all_body_campaign_pr3b import AllBodyCampaign,ALL_BODIES
from simulation.offworld_mvp.build8.three_arm_stage1.RENDEZVOUS_V2_PAIRED_REPLAY_TEST_ONLY import replay
from simulation.offworld_mvp.build8.three_arm_stage1.moon_price_precedence_kt_20261023.floor_check import check
from simulation.offworld_mvp.build8.three_arm_stage1.multi_project_rule_selection_kt_20261022.selection_rule import tripwire_check

CONFIG=json.loads((HERE/"scenario.json").read_text())
old_config=json.loads(pinned(BASE/"scenario.json"))
old_identity=json.loads(pinned(BASE/"input_identity.json"))
old_summary=json.loads(pinned(BASE/"summary.json"))
assert CONFIG["material_families"]==old_config["material_families"]
assert list(CONFIG["material_families"])==list(old_config["material_families"])
assert all(CONFIG[k]==old_config[k] for k in old_config if k not in ("family_assignment","organics_placeholder_origin"))

class RefillCampaign(s.FundedCampaign):
    def __init__(self,*args,**kwargs):
        self.refill_share=D(CONFIG["treasury_return_appropriation_share_levels"][0])
        self.refill_rows=[]
        self.processed_receipts=set()
        super().__init__(*args,**kwargs)

    def _definition(self,*args):
        definition=super()._definition(*args)
        definition["appropriations"]=[]
        definition["scripted_appropriations_enabled"]=False
        return definition

    def on_year(self,year,k,rows):
        super().on_year(year,k,rows)
        # Original receipt-funded appropriation callback, unchanged for public owners.
        # Private owner receipts already settled to the sponsor's own account.
        for key,p in self.project_states.items():
            destination=p.owner_destination
            if destination["destination_kind"]!="country_treasury":continue
            for receipt in p.return_receipts:
                if receipt["kind"]!="owner":continue
                receipt_key=(p.project,receipt["return_tx"])
                eligible=int(receipt["year"])+int(destination["delay_years"])
                if receipt_key in self.processed_receipts or eligible>year:continue
                amount=D(receipt["amount"])*self.refill_share
                self.processed_receipts.add(receipt_key)
                if amount==0:continue
                rule={"receipt_offset":int(receipt["year"])-p.start_year,
                      "paid_offset":int(year)-p.start_year,"amount":str(amount),
                      "reason":"TEST_ONLY_AUTHORED_TREASURY_RETURN_SHARE"}
                p.definition["appropriations"].append(rule)
                try:self.lifecycles[key]._appropriate(k,year)
                finally:p.definition["appropriations"].pop()
                record=p.appropriations[-1]
                assert record["source_return_tx"]==receipt["return_tx"]
                assert record["destination_account"]=="route1:budget:"+p.sponsor
                self.refill_rows.append({"year":year,"project":p.project,"sponsor":p.sponsor,
                    "source":destination["account"],"receipt_tx":receipt["return_tx"],
                    "refill_tx":record["tx"],"amount":str(amount),"eligible_year":eligible})
        k.assert_invariants()

def main():
    before=sha(DB.read_bytes())
    print("DB_BEFORE",before,flush=True)
    assert before==old_identity["world_db_before_sha256"]
    m.WORLD=StudyWorld(CONFIG,ALL_BODIES)
    try:
        s.FundedCampaign=RefillCampaign
        s.OUT=SCRATCH
        m.write=s.write
        m._total_money=s._conservation_total
        base,scenario_bytes,_,prices,_=m.load_inputs()
        price_path=BASE/CONFIG["merged_price_file"]
        check(price_path)
        price_bytes=price_path.read_bytes()
        assert sha(price_bytes)==old_identity["price_table_sha256"]==CONFIG["merged_price_sha256"]
        audit=json.loads(price_bytes)
        portfolio=json.loads(pinned(BASE/"scenario_portfolio.json"))
        portfolio["family_assignment"]={"source":"PAID_A1_STUDY_FINDINGS","status":"STUDY_FINDING",
               "boundary":"Categorical study findings only; existing synthetic economic table, no empirical reserve"}
        portfolio["world_id"]=CONFIG["world_id"]
        (HERE/"scenario_portfolio.json").write_text(json.dumps(portfolio,indent=2)+"\n")
        original_case=s.case_scenario
        def effective_case(base,case):
            d=original_case(base,case)
            d["sponsor_refill_sweep"]={"treasury_return_appropriation_share":case["refill_share"],
                "sale_cap":CONFIG["sales_caps"][0],"price_multiplier":case["price_multiplier"],
                "authored_scenario_sha256":sha((HERE/"scenario.json").read_bytes()),
                "classification":"TEST_ONLY_NONCANON"}
            for name,family in CONFIG["material_families"].items():
                d["material_families"][name]=dict(family)
                d["material_families"][name]["unit_sale_price"]=str(D(family["unit_sale_price"])*D(case["price_multiplier"]))
            d["world_id"]=CONFIG["world_id"]
            return d
        s.case_scenario=effective_case
        cases=old_identity["cases"]
        assert len(cases)==1
        identity={"baseline_commit":PIN,"baseline_input_hash":old_identity["run_identity_sha256"],
            "authored_scenario_sha256":sha((HERE/"scenario.json").read_bytes()),
            "authored_ownership_sha256":digest(CONFIG["sponsor_owner_types"]),
            "base_scenario_sha256":sha(scenario_bytes),"price_table_sha256":sha(price_bytes),
            "family_table_sha256":sha(json.dumps(CONFIG["material_families"],separators=(",",":")).encode()),
            "world_db_before_sha256":before,**m.WORLD.identity,
            "return_routing":{str(k):v for k,v in DESTINATIONS.items()},"cases":cases}
        identity["run_identity_sha256"]=digest(identity)
        (HERE/"input_identity.json").write_text(json.dumps(identity,sort_keys=True,indent=2)+"\n")
        print("RUN_IDENTITY",json.dumps(identity,sort_keys=True),flush=True)
        control=replay(AllBodyCampaign(body_count=len(ALL_BODIES),ceilings_enabled=True))
        assert control==old_summary["route1_hash"]==m.EXPECTED_ROUTE1
        print("CONTROL_HASH",control,flush=True)
        parity=m.ceres_equivalence(base,prices)
        assert parity["result"]=="PASS"
        print("CERES_EQUIVALENCE",json.dumps(parity,sort_keys=True),flush=True)
        firewall=tripwire_check()
        assert firewall["deliberate_hidden_field"]=="REJECTED"
        report,campaign,kernel=s.run_case(cases[0],base,scenario_bytes,price_bytes,prices,audit)
        after=sha(DB.read_bytes())
        print("DB_AFTER",after,flush=True)
        assert before==after
        for module in tuple(sys.modules.values()):
            source=getattr(module,"__file__",None)
            if source and Path(source).resolve() in pinned_reads:
                raise RuntimeError(f"Dirty source imported: {source}")
        inventory,checks=project_inventory(campaign,kernel,report["year_range"],m.WORLD.identity)
        checks.update(check_replay(campaign,kernel,inventory,checks,CONFIG,report,
            json.loads((HERE.parent/"inventory_kt_20261227/inventory.json").read_text()),
            json.loads(pinned(BASE/"scenario_portfolio.json"))["family_assignment"]["family"],base["project"]["owner_type"]))
        checks.update(input_hash=identity["run_identity_sha256"],baseline_input_hash=identity["baseline_input_hash"],
            control_hash=control,database_sha256_before=before,database_sha256_after=after,
            ceres_equivalence=parity,selector_firewall=firewall)
        write_exports(HERE,inventory,checks)
        print("RESULTS",json.dumps({k:v for k,v in checks.items() if k not in ("cumulative_by_year","body_changes","study_findings_by_body")},sort_keys=True),flush=True)
    finally:
        m.WORLD.close()

if __name__=="__main__":
    main()
