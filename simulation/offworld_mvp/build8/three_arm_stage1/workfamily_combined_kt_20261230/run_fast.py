"""Step 6: full-clock shared deposits and receipt-funded expansions."""
from pathlib import Path
from collections import Counter,defaultdict
from copy import deepcopy
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
import csv, io, json, gzip, time, hashlib, sys
import run_case as r
import run_life as life
import run_multi_project as m
import run_sweep as s
import expansion as ex
import settlements as st
import checkpoint_gate as gate
import simulation.offworld_mvp.build8.route1_gate2 as original_gate
import os
import fast_runtime
import growth
import frontier
import local_demand as local
import local_export
import owner_reinvestment as owner
import chunk_checkpoint as chunks
import growth3
import physical_place as pp
import habitat as hb
import demand
import capital
import moneyloop
import settlement_trade as trade
import workfamily as wf
from inventory import project_inventory,write_exports
from build_targets import source_inputs
H=r.HERE; CFG=json.loads((H/os.environ.get("CONTINUATION_SCENARIO","local_demand_settings.json")).read_text()); SET=CFG["step6"]; OLD=H.parent/"site_life_kt_20261227"; OLD5=H.parent/"settlement_layer_kt_20261227"
dump=life.dump
OUTPUT=H/os.environ.get("CONTINUATION_OUTPUT","runs")
INPUT_HASH=r.sha((H/os.environ.get("CONTINUATION_SCENARIO","local_demand_settings.json")).read_bytes())

def read(p):return json.loads(p.read_text())
def csvwrite(p,rows):
    if rows:life.write_csv(p,list(rows[0]),([x[k] for k in rows[0]] for x in rows))
def deposit_trace(campaign,years):
    events=list(campaign.book.events)
    if not campaign.enabled:
        for p in campaign.project_states.values():
            f=p.definition["material_family"]
            for x in p.physical:
                if x["stage"]=="EXTRACTED":
                    events.append(dict(year=x["year"],body=p.body,family=f,action="EXTRACTION",project_id=p.project,units=str(F(x["actual"])/F(p.family_value("quantity_per_operation")))))
    events.sort(key=lambda x:x["year"])
    by=defaultdict(list)
    for e in events:by[e["year"]].append(e)
    balance={};discovered=defaultdict(F);extracted=defaultdict(F);history=[];yearly={};exhausted=set()
    for y in range(years[0],years[1]+1):
        for e in by[y]:
            key=e["body"],e["family"];q=F(e["units"])
            if e["action"]=="STUDY_FOUND":balance[key]=q
            elif e["action"]=="EXTRACTION":balance[key]-=q;extracted[key]+=q
            elif e["action"]=="PRICE_TRANCHE":balance[key]+=q
            else:balance[key]+=q;discovered[key]+=q
            assert balance[key]>=0
            if balance[key]==0:exhausted.add(key)
            if "remaining_units" in e:assert F(e["remaining_units"])==balance[key]
            e["remaining_units"]=str(balance[key])
        for (b,f),q in sorted(balance.items()):
            history.append(dict(year=y,body=b,family=f,known_deposit_units=str(q),discovered_units=str(discovered[b,f]),extracted_units=str(extracted[b,f])))
        yearly[y]=dict(known_deposit_units=str(sum(balance.values(),F(0))),discovered_units=str(sum(discovered.values(),F(0))))
    if campaign.enabled:assert balance==campaign.book.balance
    return events,history,yearly,sorted([list(k) for k,q in balance.items() if q==0]),sorted([list(k) for k in exhausted])
def settle(directory,inv,identity,place):
    data=read(directory/"targets.json");status=read(directory/"body_year_status.json")
    src=dict(bodies=inv["body_catalog"],sponsors=inv["sponsor_catalog"],years=inv["year_range"],world=inv["world_id"],
        cells={(x[0],x[1]):x for x in status["rows"]},sites={},source_identity=identity["run_identity_sha256"],
        input_files={"targets":st.describe(directory/"targets.json"),"status":st.describe(directory/"body_year_status.json")},
        source_records=len(data["records"]),trace_missing=[],hidden_clean=place["hidden_clean_views"],hidden_rejected=place["hidden_injections_rejected"])
    for x in data["records"]:
        body=x["body"]
        groups=src["sites"].setdefault(body,([],[],[]))
        if x["target"]=="SURFACE_INFRASTRUCTURE":groups[0].append(x)
        elif x["kind"]=="JOBS_AND_CREW":groups[1].append(x)
        elif x["kind"]=="RESIDENT_PRESENCE":groups[2].append(x)
    cfg=read(H/"settings.json")
    with localcontext() as ctx:
        ctx.prec=cfg["decimal_working_precision"]
        canon=st.canon_registry(r.DB,cfg)
        ss,col,rows=st.case(directory.name,directory.name,src,cfg,cfg["values"],canon,dict(settings_sha256=st.sha(H/"settings.json")),D(1).scaleb(-cfg["flow_decimal_places"]))
    return ss,{int(row[0]):dict(zip(col,row)) for row in rows}
def compare_control(source,report,inv,rows,campaign):
    old=json.loads(gzip.decompress((OLD/"replay_evidence"/(source+".json.gz")).read_bytes()))
    oinv=read(OLD/source/"inventory.json");olife=read(OLD/source/"site_lifecycle.json")
    old_chain={x["project_id"]:x for x in old["non_ceres_chain"]};new_chain={x["project_id"]:x for x in m.jsonable(report["non_ceres_chain"])}
    differences=dict(report_keys=[k for k in old if k not in ("runtime_seconds","elapsed_seconds","wall_seconds","source_authored_scenario_sha256") and k in report and old[k]!=m.jsonable(report[k])],
        project_details=[k for k in set(old_chain)|set(new_chain) if old_chain.get(k)!=new_chain.get(k)],
        commissioned=[x["project_id"] for x in inv["assets"] if x not in oinv["assets"]]+[x["project_id"] for x in oinv["assets"] if x not in inv["assets"]],
        lifecycle=[x["project_id"] for x in rows if x not in olife]+[x["project_id"] for x in olife if x not in rows],
        cash_blocks=[] if m.jsonable(campaign.cash_blocks)==read(OLD/source/"cash_blocks.json") else ["cash_blocks"],decision_refs=[] if inv["start_decisions"]==oinv["start_decisions"] else ["start_decisions"])
    differences["authored_input_metadata"]={"step4":old.get("source_authored_scenario_sha256"),"step6":report.get("source_authored_scenario_sha256")}
    return differences
def main():
    OUTPUT.mkdir(exist_ok=True)
    st.HERE=OUTPUT
    ex.SETTINGS=SET
    local.CONFIG=CFG["local_demand"];local.DEMOGRAPHY=read(H/"settings.json");local.CLOCK=CFG["clock"]
    local.MIGRATION=read(H/"migration_settings.json")
    local.ENGINE=read(H/"engine_settings.json")
    local.BUNDLE=read(H/"bundle_settings.json")
    assert r.sha((H/"bundle_settings.json").read_bytes())==CFG["bundle"]["sha256"]
    assert CFG["frontier"]["D_share"]==local.BUNDLE["depot_discount"]
    print("BUNDLE_SETTINGS_SHA256",CFG["bundle"]["sha256"],flush=True)
    print("BUNDLE_SETTINGS",json.dumps(local.BUNDLE),flush=True)
    assert r.sha((H/"engine_settings.json").read_bytes())==CFG["engine"]["sha256"]
    print("ENGINE_SETTINGS_SHA256",CFG["engine"]["sha256"],flush=True)
    print("ENGINE_SETTINGS",json.dumps(local.ENGINE),flush=True)
    assert r.sha((H/"migration_settings.json").read_bytes())==CFG["migration"]["sha256"]
    for spec in SET["runs"]:
        name=spec["name"]
        if name in local.MIGRATION["workforce_fraction_by_run"]:
            assert spec["workforce_fraction"]==local.MIGRATION["workforce_fraction_by_run"][name]
            assert spec["migration_response"]==local.MIGRATION["annual_response"][name]
            assert spec["institutional_scale"]==local.ENGINE["scale_by_run"][name]
    print("MIGRATION_SETTINGS_SHA256",CFG["migration"]["sha256"],flush=True)
    print("MIGRATION_SETTINGS",json.dumps(local.MIGRATION),flush=True)
    print("MARKET_SETTINGS",json.dumps(CFG["market"]),flush=True)
    print("GROWTH_SETTINGS",json.dumps(CFG["growth"]),flush=True)
    print("LOCAL_SETTINGS",json.dumps(local.CONFIG),flush=True)
    print("OWNER_SETTINGS",json.dumps(CFG["owner_reinvestment"]),flush=True)
    frontier.CONFIG=CFG["frontier"];frontier.LADDER=read(H/"region_ladder.json");frontier.THRESHOLD=F(read(H/"place_settings.json")["orbital"]["annual_shipment_threshold"])
    assert r.sha((H/"region_ladder.json").read_bytes())==frontier.CONFIG["region_ladder_sha256"]
    print("FRONTIER_SETTINGS",json.dumps(frontier.CONFIG),flush=True)
    print("REGION_LADDER",json.dumps(frontier.LADDER),flush=True)
    fast_runtime.enable()
    gate.PLUMBING=CFG["plumbing"]; gate.CLOCK={key:int(CFG["clock"][key]) for key in ("start_year","end_year")}
    original_gate.run_gate2=gate.run_gate2
    before=r.sha(r.DB.read_bytes());print("DB_BEFORE",before,flush=True);assert before==SET["expected_database_sha256"]
    control=SET["recorded_control_sha256"];assert control==m.EXPECTED_ROUTE1==r.old_summary["route1_hash"];print("RECORDED_CONTROL",control,flush=True)
    print("SETTINGS_SHA256",INPUT_HASH,flush=True)
    source=source_inputs(life.PLACE)
    rv=list(csv.DictReader(io.StringIO(source["rendezvous_v2_prices"].decode("utf-8-sig"))))
    combined=list(csv.DictReader(io.StringIO(source["combined_prices"].decode("utf-8-sig"))))
    m.WORLD=r.StudyWorld(CFG,r.ALL_BODIES)
    try:
        m.write=s.write;m._total_money=s._conservation_total
        base,scenario_bytes,_,prices,_=m.load_inputs()
        price_path=r.BASE/CFG["merged_price_file"];r.check(price_path);price_bytes=price_path.read_bytes()
        assert r.sha(price_bytes)==r.old_identity["price_table_sha256"]
        audit=json.loads(price_bytes);portfolio=read(H/"scenario_portfolio.json")
        from simulation.offworld_mvp.build8.route1_gate1 import EARTH_V4_ROOT
        earth=growth3.load_earth(EARTH_V4_ROOT,CFG["clock"])
        demand.load_inputs(EARTH_V4_ROOT,CFG["clock"])
        quotes=growth3.quote_table(audit,CFG["clock"]);pp.QUOTES=quotes;capital.BASE_QUOTES=__import__("copy").deepcopy(quotes)
        hb.FACTORS=hb.read_factors();dump(H/"habitat_factors.json",hb.FACTORS)
        print("HABITAT_INPUTS",json.dumps(hb.SET),growth3.sha(H/"habitat_settings.json"),growth3.sha(H/"habitat_factors.json"),flush=True)
        print("PHYSICAL_PLACE_INPUTS",json.dumps(pp.SET),growth3.sha(H/"physical_place_settings.json"),flush=True)
        quote_p=H/"propulsion_quotes.json";dump(quote_p,quotes)
        growth3.SOURCES["propulsion_quotes.json"]=growth3.sha(quote_p)
        print("GROWTH3_INPUTS",json.dumps(growth3.SET),json.dumps(growth3.SOURCES),flush=True)
        print("NO_DV_INPUTS",sorted(set(m.ALL_BODIES)-set(quotes[str(CFG["clock"]["start_year"])])),flush=True)
        if os.environ.get("RUN_EQUIVALENCE"):
            s.OUT=OUTPUT/"equivalence";s.OUT.mkdir(exist_ok=True)
            parity=m.ceres_equivalence(base,prices);dump(OUTPUT/"equivalence.json",parity);print("EQUIVALENCE",json.dumps(parity),flush=True);assert parity["ordered_zero_tolerance"] and parity["transaction_counts"]==[8798,8798] and parity["event_count"]==290
        firewall=r.tripwire_check();assert firewall["deliberate_hidden_field"]=="REJECTED";dump(OUTPUT/"hidden_field_test.json",firewall)
        orig=s.case_scenario;results=[];all_years=[]
        if "--resume" in sys.argv and not os.environ.get("ONLY_RUN"):
            results=read(OUTPUT/"results.json") if (OUTPUT/"results.json").exists() else []
            for done in results:
                with (OUTPUT/done["name"]/"yearly.csv").open() as f:all_years.extend(csv.DictReader(f))
            print("RESUMING_COMPLETED", [x["name"] for x in results],flush=True)
        oldhash=r.sha((OLD/"scenario.json").read_bytes())
        for spec in SET["runs"]:
            name=spec["name"]
            if not spec["B"]:assert D(spec["second_project_cost_share"])==D(SET["default_second_project_cost_share"])
            if os.environ.get("ONLY_RUN") and name!=os.environ["ONLY_RUN"]:continue
            if name in {x["name"] for x in results}:continue
            directory=OUTPUT/name;directory.mkdir(exist_ok=True);start_time=time.monotonic()
            growth3.SPEC=spec;capital.SPEC=spec;trade.ACTIVE_SPEC=spec
            hb.FACTORS=wf.correct_factors(hb.read_factors(),hb.SET) if wf.active(spec,'CORRECT') else hb.read_factors()
            hb.ACTIVE_YEAR=CFG['clock']['start_year']
            dump(H/"habitat_factors.json",hb.FACTORS)
            dump(directory/"habitat_factors_used.json",hb.FACTORS)
            print("WORKFAMILY_INPUTS",json.dumps(wf.spec_cfg(spec)),wf.input_hashes(),flush=True)
            print("CAPITAL_INPUTS",json.dumps(capital.SET),growth3.sha(H/"capital_settings.json"),flush=True)
            if growth3.active("E"):spec["earth_output"]=earth
            frontier.QUOTES=quotes
            print("START",name,json.dumps(spec),flush=True)
            src=next(x for x in CFG["site_life_runs"] if x["name"]==spec["source"])
            families=life.effective_families(src);case=deepcopy(r.old_identity["cases"][0])
            case["price_multiplier"]=spec["price_multiplier"]
            for family in families.values():
                family["unit_sale_price"]=str(D(family["unit_sale_price"])*D(case["price_multiplier"]))
            fast_runtime.RETENTION_YEARS=spec["retention_years"]
            gate.MODE=spec["checkpoint_mode"]
            print("FAMILY_PRICE_TABLE",json.dumps(families),flush=True)
            def effective_case(authored,case):
                d=orig(authored,case);d["sponsor_refill_sweep"]={"treasury_return_appropriation_share":case["refill_share"],"sale_cap":src["site_lifetime_years"]-1,"price_multiplier":case["price_multiplier"],"authored_scenario_sha256":oldhash,"classification":"TEST_ONLY_NONCANON"}
                d["material_families"]=deepcopy(families);d["world_id"]=CFG["world_id"];d["site_life"]=src
                return d
            ex.SPEC=spec;local.SPEC=spec;s.case_scenario=effective_case;s.FundedCampaign=owner.OwnerCampaign if spec["demand_enabled"] else frontier.FrontierControl;s.SharedTreasuryLifecycle=ex.ExpandedLifecycle
            s.OUT=directory
            identity=dict(source_step4_commit=SET["source_step4_commit"],settings_sha256=INPUT_HASH,original_step6_settings_sha256=life.AUTH_HASH,checkpoint_source_sha256=r.sha((H/"checkpoint_gate.py").read_bytes()),fast_source_sha256=r.sha((H/"fast_runtime.py").read_bytes()),settings=spec,local_demand=CFG["local_demand"],local_source_sha256=r.sha((H/"local_demand.py").read_bytes()),plumbing=CFG["plumbing"],family_price_table=families,site_life=src,recorded_control_hash=control,control_recomputed=False,
                place_settings_sha256=life.PLACE_HASH,settlement_settings_sha256=st.sha(H/"settings.json"),price_table_sha256=r.sha(price_bytes),base_scenario_sha256=r.sha(scenario_bytes),database_sha256_before=before,**m.WORLD.identity)
            identity["habitat_inputs"]=hb.SET;identity["habitat_settings_sha256"]=growth3.sha(H/"habitat_settings.json");identity["habitat_factors_sha256"]=growth3.sha(H/"habitat_factors.json");identity["habitat_source_sha256"]=growth3.sha(H/"habitat.py");identity["physical_place_inputs"]=pp.SET;identity["physical_place_sha256"]=growth3.sha(H/"physical_place_settings.json");identity["physical_place_source_sha256"]=growth3.sha(H/"physical_place.py");identity["growth3_inputs"]=growth3.SET;identity["growth3_sha256"]=growth3.sha(H/"growth3_settings.json");identity["growth3_sources"]=growth3.SOURCES;identity["bundle"]=CFG["bundle"];identity["bundle_inputs"]=local.BUNDLE;identity["engine"]=CFG["engine"];identity["engine_inputs"]=local.ENGINE;identity["migration"]=CFG["migration"];identity["migration_inputs"]=local.MIGRATION;identity["frontier"]=CFG["frontier"];identity["frontier_source_sha256"]=r.sha((H/"frontier.py").read_bytes());identity["growth"]=CFG["growth"];identity["owner_reinvestment"]=CFG["owner_reinvestment"];identity["owner_source_sha256"]=r.sha((H/"owner_reinvestment.py").read_bytes());identity["run_identity_sha256"]=r.digest(identity);dump(directory/"input_identity.json",identity)
            growth.CONFIG=CFG["growth"]
            if spec["A"] or spec["C"] or spec["shared_demand"]:
                s.FundedCampaign=frontier.FrontierCampaign
                identity["market"]=CFG["market"];identity["market_source_sha256"]=r.sha((H/"simple_market.py").read_bytes())
                identity["growth_source"]=r.sha((H/"growth.py").read_bytes())
                identity.pop("run_identity_sha256")
                identity["run_identity_sha256"]=r.digest(identity)
                dump(directory/"input_identity.json",identity)
            identity["demand_inputs"]=demand.SET;identity["demand_sources"]=demand.SOURCES;identity["demand_source_sha256"]=r.sha((H/"demand.py").read_bytes());identity.pop("run_identity_sha256",None);identity["run_identity_sha256"]=r.digest(identity);dump(directory/"input_identity.json",identity)
            identity["capital_inputs"]=capital.SET;identity["capital_settings_sha256"]=growth3.sha(H/"capital_settings.json");identity["capital_source_sha256"]=growth3.sha(H/"capital.py");identity.pop("run_identity_sha256",None);identity["run_identity_sha256"]=r.digest(identity);dump(directory/"input_identity.json",identity)
            gate.RUN_DIRECTORY=directory
            identity["moneyloop_inputs"]=moneyloop.SET;identity["moneyloop_settings_sha256"]=growth3.sha(H/"moneyloop_settings.json");identity["moneyloop_source_sha256"]=growth3.sha(H/"moneyloop.py");identity.pop("run_identity_sha256",None);identity["run_identity_sha256"]=r.digest(identity);dump(directory/"input_identity.json",identity)
            print("MONEYLOOP_INPUTS",json.dumps(moneyloop.SET),identity["moneyloop_settings_sha256"],flush=True)
            identity["trade_inputs"]=trade.SET;identity["trade_settings_sha256"]=growth3.sha(H/"trade_settings.json");identity["trade_source_sha256"]=growth3.sha(H/"settlement_trade.py");identity.pop("run_identity_sha256",None);identity["run_identity_sha256"]=r.digest(identity);dump(directory/"input_identity.json",identity)
            print("TRADE_INPUTS",json.dumps(trade.SET),identity["trade_settings_sha256"],flush=True)
            identity["workfamily_inputs"]=wf.input_hashes();identity.pop("run_identity_sha256");identity["run_identity_sha256"]=r.digest(identity);dump(directory/"input_identity.json",identity)
            gate.RUN_IDENTITY=identity["run_identity_sha256"]
            gate.RESUME_FILE=Path(os.environ["RESUME_CHECKPOINT"]) if os.environ.get("RESUME_CHECKPOINT") else None
            with (directory/"progress_yearly.csv").open("x") as f:
                f.write("year,projects_started_so_far,seconds_this_year,elapsed_seconds,current_rss_kib,peak_rss_kib\n")
                if gate.RESUME_FILE:
                    previous=gate.RESUME_FILE.parent/"progress_yearly.csv"
                    checkpoint_year=int(gate.RESUME_FILE.stem.split("_")[-1])
                    for line in previous.read_text().splitlines()[1:]:
                        if int(line.split(",")[0])<=checkpoint_year:f.write(line+"\n")
            with (directory/"checkpoint_memory.csv").open("x") as f:
                f.write("year,mode,current_before_kib,peak_before_kib,current_after_kib,peak_after_kib,bytes\n")
                if gate.RESUME_FILE:
                    for line in (gate.RESUME_FILE.parent/"checkpoint_memory.csv").read_text().splitlines()[1:]:
                        if int(line.split(",")[0])<=checkpoint_year:f.write(line+"\n")
                    with (directory/"progress.log").open("w") as out:
                        for line in (gate.RESUME_FILE.parent/"progress.log").read_text().splitlines():
                            if int(line.split()[0])<=checkpoint_year:out.write(line+"\n")

            report,campaign,kernel=s.run_case(case,base,scenario_bytes,price_bytes,prices,audit)
            assert len(campaign.frontier_log)==sum(CFG["clock"]["end_year"]-a+1 for a in [CFG["clock"]["start_year"]]*(len(campaign.requesters)-len(getattr(campaign,"new_demand",{}).get("entries",[])))+[x["year"] for x in getattr(campaign,"new_demand",{}).get("entries",[])])
            if hasattr(campaign,"new_demand"):dump(directory/"demand_records.json",campaign.new_demand)
            if hasattr(campaign,"trade_records"):
                from history import dump_trade
                dump_trade(directory/"trade_records.json",campaign.trade_records)
            if hasattr(getattr(campaign,"local",None),"workfamily_rows"):csvwrite(directory/"workfamily_body_year.csv",campaign.local.workfamily_rows)
            if hasattr(campaign,"capital_records"):
                from history import History
                dump(directory/"capital_records.json",{k:list(v) if isinstance(v,History) else v for k,v in campaign.capital_records.items()})
            csvwrite(directory/"frontier_sponsor_year.csv",campaign.frontier_log)
            dump(directory/"frontier_discounts.json",campaign.discount_log)
            dump(directory/"frontier_depots.json",campaign.depot_log)
            dump(directory/"frontier_nodes.json",campaign.node_log)
            # Include any last-clock-year starts that do not yet have commissioned assets.
            projects={p.project for p in campaign.project_states.values()}
            refs=[dict(project_id=e.inputs[0],decision_reference=e.id,year=e.year,sponsor=e.actor_id)
                  for e in kernel.events if e.action.value=="DEVELOP" and e.result=="DEVELOPMENT"
                  and e.inputs and e.inputs[0] in projects]
            assert len(refs)==len(projects)==len({x["project_id"] for x in refs})
            dump(directory/"start_references.json",refs)
            from ordered_digest import digests
            dump(directory/"ordered_kernel_digest.json",digests(kernel,m.jsonable))
            inv,checks=project_inventory(campaign,kernel,report["year_range"],m.WORLD.identity);write_exports(directory,inv,checks)
            rows=life.life_rows(campaign,kernel,inv);dump(directory/"site_lifecycle.json",rows);dump(directory/"cash_blocks.json",campaign.cash_blocks)
            if spec["shared_demand"]:
                csvwrite(directory/"market_yearly.csv",campaign.market.rows)
                dump(directory/"market_offers.json",campaign.market.offers)
                if pp.enabled(spec,"FREIGHT"):
                    txs=[dict(id=t.id,year=t.year,amount=str(t.amount),source=t.source_account,destination=t.destination_account,parents=list(t.parent_ids)) for t in kernel.state.transactions if t.destination_account==pp.ACCOUNT]
                    dump(directory/"freight_account.json",dict(account=pp.ACCOUNT,opening="0",closing=str(kernel.state.accounts[pp.ACCOUNT].balance) if pp.ACCOUNT in kernel.state.accounts else "0",transactions=txs))
                csvwrite(directory/"market_cash_audit.csv",campaign.market.cash_audit)
                assert not spec["shared_earth_account"] or campaign.market.buyer==campaign.scenario["project"]["buyer"]["account"]
            dump(directory/"earth_market_opening.json",{"balance":campaign.market_opening_balance,"account":campaign.scenario["project"]["buyer"]["account"]})
            if spec["control_compare"]:
                diffs=compare_control(spec["source"],report,inv,rows,campaign);dump(directory/"control_comparison.json",diffs)
                print("S0_COMPARISON",name,json.dumps(diffs),flush=True);assert not any(v for k,v in diffs.items() if k!="authored_input_metadata"),"S0 economic mismatch"
            if spec["A"] or spec["C"] or spec["shared_demand"]:
                for key in ("changes","additions","choices","annual","maintenance","price_rows"):
                    dump(directory/(key+".json"),getattr(campaign,key))
                # Historical fixed-capacity place summaries would backdate additions.
                place={"basis":"See annual.json, changes.json and local_body_year.csv for actual annual capacity and jobs"}
            else:
                place=life.derive_places(directory,inv,report,portfolio,audit,rv,combined,campaign,kernel,identity)
            if spec["demand_enabled"]:
                settlement,sy=local_export.live(directory,campaign.local)
                csvwrite(directory/"migration_body_year.csv",campaign.local.arrival_rows)
                csvwrite(directory/"institutional_body_year.csv",campaign.local.inst_rows)
                csvwrite(directory/"institutional_payments.csv",campaign.local.inst_payments)
                csvwrite(directory/"sponsor_budget_year.csv",campaign.local.sponsor_rows)
                csvwrite(directory/"housing_growth.csv",campaign.local.housing_rows)
                dump(directory/"settlement_programs.json",list(campaign.local.programs.values()))
                dump(directory/"program_years.json",list(campaign.local.program_rows))
            else:
                settlement,sy=settle(directory,inv,identity,place)
                local_export.off(directory,campaign,inv,local.CONFIG,spec,local.DEMOGRAPHY,local.CLOCK)
            events,history,dep,exhausted,ever=deposit_trace(campaign,inv["year_range"])
            dump(directory/"deposit_events.json",events);csvwrite(directory/"deposits_yearly.csv",history)
            dump(directory/"expansion_decisions.json",campaign.expansions);dump(directory/"selection_decisions.json",campaign.selections)
            dump(directory/"earmark_receipts.json",campaign.earmark_rows);dump(directory/"pooled_spending.json",campaign.pooled_spending);dump(directory/"sponsor_limit_blocks.json",campaign.blocked)
            # Record the opening clock cell (no inherited campaign callback).
            byyear={x["year"]:x for x in campaign.owner_yearly}
            blank={k:("0" if isinstance(v,str) else 0) for k,v in campaign.owner_yearly[0].items()}
            first=inv["year_range"][0];byyear[first]=dict(blank,year=first)
            owner_years=[byyear[y] for y in range(first,inv["year_range"][1]+1)]
            csvwrite(directory/"owner_yearly.csv",owner_years)
            body_blank=[dict(year=first,body=b,opening="0",inflow="0",outflow="0",closing="0",residual="0") for b in inv["body_catalog"]]
            csvwrite(directory/"owner_body_conservation.csv",body_blank+list(campaign.owner_cash))
            dump(directory/"owner_decisions.json",campaign.owner_decisions)
            dump(directory/"owner_funding.json",campaign.owner_funded)
            funded={x["project_id"] for x in campaign.owner_funded}
            missing=funded-{x["candidate"] for x in campaign.owner_decisions if x["result"]=="FUNDED" and x.get("decision_reference")}
            assert not missing,missing
            assert len(campaign.owner_cash)+len(body_blank)==len(inv["body_catalog"])*(inv["year_range"][1]-first+1)
            starts=campaign.started;expansions=campaign.expansions;by_family=Counter(x["family"] for x in expansions)
            spread=Counter((x["body"],x["family"]) for x in rows);body_counts=Counter(x["body"] for x in rows)
            with (directory/"progress_yearly.csv").open() as f:
                memory_rows={int(row["year"]):row for row in csv.DictReader(f)}
            blocked_year=defaultdict(set)
            for block in campaign.cash_blocks:blocked_year[block["year"]].add(block["project_id"])
            yearly=[]
            for y in range(inv["year_range"][0],inv["year_range"][1]+1):
                yr=dict(run=name,year=y,projects_started=sum(x["year"]==y for x in starts),
                    sites_operating=sum(y in x["sale_years"] or x["commission_year"]==y for x in rows),
                    blocked_sites=len(blocked_year[y]),current_rss_kib=memory_rows[y]["current_rss_kib"],peak_rss_kib=memory_rows[y]["peak_rss_kib"],crew=sy[y]["base_jobs"],residents=sy[y]["residents"],settlements=sy[y]["settlements"],required_import_tonnes=sy[y]["required_import_tonnes"],**dep[y],**{k:v for k,v in byyear[y].items() if k!="year"})
                yearly.append(yr)
            csvwrite(directory/"yearly.csv",yearly);all_years.extend(yearly)
            details=dict(name=name,settings=spec,identity=identity["run_identity_sha256"],first_projects=len(starts)-len(expansions),further_projects=len(expansions),
                further_by_family=dict(by_family),project_count_per_body=dict(body_counts),project_count_per_body_family=[dict(body=b,family=f,projects=n) for (b,f),n in sorted(spread.items())],
                highest_body_count=max(body_counts.values(),default=0),highest_body_family_count=max(spread.values(),default=0),
                body_family_spread=dict(Counter(spread.values())),exhausted_deposits=exhausted,ever_exhausted_deposits=ever,total_discovered=yearly[-1]["discovered_units"],
                last_start_year=max(x["year"] for x in starts),committed=str(sum((D(x["total_capital_commitment"]) for x in starts),D(0))),returned=report["money_returned"],
                refilled=str(sum((D(x["amount"]) for x in campaign.refill_rows),D(0))),earmarked=str(sum((D(x["amount"]) for x in campaign.earmark_rows),D(0))),
                earmarked_spent=str(sum((D(x["earmarked_spent"]) for x in expansions),D(0))),pooled_expansion_spent=str(sum((D(x["total_commitment"])-D(x["earmarked_spent"])-D(x.get("owner_reinvestment_spent","0")) for x in expansions),D(0))),
                sites_operating_2226=yearly[-1]["sites_operating"],crew_2226=yearly[-1]["crew"],residents_2226=yearly[-1]["residents"],settlements_2226=yearly[-1]["settlements"],
                further_bodies_by_owner_type={typ:sorted({x["body"] for x in expansions if x["owner_type"]==typ}) for typ in sorted({x["owner_type"] for x in expansions})},
                blocked_only_by_sponsor_limit=len(campaign.blocked),cash_blocked_sites=sorted({x["project_id"] for x in campaign.cash_blocks if x["profitable"]}),
                family_price_table=families,peak_rss_kib=chunks.memory()[1],place=place,inventory_checks=checks,settlement=settlement,runtime_seconds=time.monotonic()-start_time)
            details.update(owner_projects=len(funded),owner_reinvestment_spent=str(sum((D(x["amount"]) for x in campaign.owner_funded),D(0))),stranded_balance=owner_years[-1]["stranded_balance"],scheduled_reinvestment_spent=str(sum((D(x["scheduled_reinvestment_spent"]) for x in owner_years),D(0))),reinvestment_received=str(sum((D(x["reinvestment_received"]) for x in owner_years),D(0))),missing_owner_decisions=len(missing),owner_body_years=len(campaign.owner_cash)+len(body_blank),owner_body_residual="0",rejections={k:sum(int(x[k]) for x in owner_years) for k in owner_years[0] if "rejected_" in k})
            dump(directory/"summary.json",details);results.append(details);dump(OUTPUT/"results.json",results);csvwrite(OUTPUT/"yearly_totals.csv",all_years)
            print("DONE",name,"first",details["first_projects"],"further",len(expansions),"operating",details["sites_operating_2226"],"residents",details["residents_2226"],"seconds",details["runtime_seconds"],flush=True)
        print("ALL_RUNS_COMPLETE",len(results),flush=True)
    finally:
        m.WORLD.close()
        after=r.sha(r.DB.read_bytes());print("DB_AFTER",after,flush=True);dump(OUTPUT/"database_hashes.json",dict(before=before,after=after));assert before==after
if __name__=="__main__":main()

