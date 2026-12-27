"""Create the isolated plumbing modifications from copied Step 6 sources."""
from pathlib import Path
p=Path(__file__).parent
def patch(name, substitutions):
    f=p/name
    t=f.read_text()
    for old,new in substitutions:
        assert t.count(old)==1,(name,old,t.count(old))
        t=t.replace(old,new)
    f.write_text(t)
patch("checkpoint_gate.py",[
("from pathlib import Path","from pathlib import Path\nimport chunk_checkpoint as chunks\nPLUMBING = None\nCLOCK = None\nMODE = None"),
('resource.getrusage(resource.RUSAGE_SELF).ru_maxrss])','*chunks.memory()])'),
('if (year-2026+1)%10 == 0 or year==2226:', 'if (year-CLOCK["start_year"]+1)%PLUMBING["log_interval_years"] == 0 or year==CLOCK["end_year"]:'),
('print(year,count,format(elapsed,".3f"),file=f,flush=True)','print(year,count,format(elapsed,".3f"),*chunks.memory(),file=f,flush=True)'),
('if (year-2026+1)%25 == 0:', 'if (year-CLOCK["start_year"]+1)%PLUMBING["checkpoint_interval_years"] == 0:'),
('        with tmp.open("xb") as f:\n            pickle.dump(dict(identity=RUN_IDENTITY,year=year,k=k,rows=rows,campaign=campaign,trial=trial,purchased=purchased,followon_funded=followon_funded,claims=claims,spent=spent,elapsed=elapsed,decimal_context=__import__("decimal").getcontext()),f,protocol=5)\n        campaign.supplier_spend.default_factory=factory\n        os.replace(tmp,path)','        try:\n            pre,post=chunks.dump(dict(identity=RUN_IDENTITY,year=year,k=k,rows=rows,campaign=campaign,trial=trial,purchased=purchased,followon_funded=followon_funded,claims=claims,spent=spent,elapsed=elapsed,decimal_context=__import__("decimal").getcontext()),path,PLUMBING["checkpoint_chunk_rows"],MODE)\n        finally:\n            campaign.supplier_spend.default_factory=factory\n        with (RUN_DIRECTORY/"checkpoint_memory.csv").open("a",newline="") as f:\n            csv.writer(f).writerow([year,MODE,*pre,*post,path.stat().st_size])'),
('        with RESUME_FILE.open("rb") as f:\n            resume=pickle.load(f)','        resume=chunks.load(RESUME_FILE)'),
])
patch("fast_runtime.py",[
("import expansion as ex","import expansion as ex\nRETENTION_YEARS = None"),
("    request = build_surplus_distribution_request",'''    # Preserve the inherited zero-retention distribution exactly.
    if RETENTION_YEARS:
        target = D(RETENTION_YEARS) * p.family_value('quantity_per_operation') * p.family_value('unit_opex')
        if reserve < target:
            shortage = target - reserve
            # Withhold only actual distributable receipts, in the authored order.
            withheld = min(shortage, owner_paid)
            owner_paid -= withheld
            shortage -= withheld
            withheld = min(shortage, financier_paid)
            financier_paid -= withheld
            shortage -= withheld
            withheld = min(shortage, local_paid)
            local_paid -= withheld
            reserve = opening - financier_paid - owner_paid - local_paid
    request = build_surplus_distribution_request'''),
])
patch("run_fast.py",[
('import fast_runtime','import fast_runtime\nimport chunk_checkpoint as chunks'),
])

patch("run_fast.py",[
('H=r.HERE; CFG=', 'H=r.HERE; CFG='),
('    fast_runtime.enable()', '    fast_runtime.enable()\n    gate.PLUMBING=CFG["plumbing"]; gate.CLOCK={key:int(CFG["clock"][key]) for key in ("start_year","end_year")}'),
('            families=life.effective_families(src);case=deepcopy(r.old_identity["cases"][0])', '''            families=life.effective_families(src);case=deepcopy(r.old_identity["cases"][0])
            case["price_multiplier"]=spec["price_multiplier"]
            for family in families.values():
                family["unit_sale_price"]=str(D(family["unit_sale_price"])*D(case["price_multiplier"]))
            fast_runtime.RETENTION_YEARS=spec["retention_years"]
            gate.MODE=spec["checkpoint_mode"]
            print("FAMILY_PRICE_TABLE",json.dumps(families),flush=True)'''),
('settings=spec,site_life=src,recorded_control_hash=', 'settings=spec,plumbing=CFG["plumbing"],family_price_table=families,site_life=src,recorded_control_hash='),
('''            if gate.RESUME_FILE is None:
                with (directory/"progress_yearly.csv").open("x") as f: f.write("year,projects_started_so_far,seconds_this_year,elapsed_seconds,peak_rss_kib\\n")
            else:
                with (directory/"progress_yearly.csv").open("x") as f: f.write("year,projects_started_so_far,seconds_this_year,elapsed_seconds,peak_rss_kib\\n")''','''            with (directory/"progress_yearly.csv").open("x") as f:
                f.write("year,projects_started_so_far,seconds_this_year,elapsed_seconds,current_rss_kib,peak_rss_kib\\n")
                if gate.RESUME_FILE:
                    previous=gate.RESUME_FILE.parent/"progress_yearly.csv"
                    checkpoint_year=int(gate.RESUME_FILE.stem.split("_")[-1])
                    for line in previous.read_text().splitlines()[1:]:
                        if int(line.split(",")[0])<=checkpoint_year:f.write(line+"\\n")
            with (directory/"checkpoint_memory.csv").open("x") as f:
                f.write("year,mode,current_before_kib,peak_before_kib,current_after_kib,peak_after_kib,bytes\\n")'''),
('            if not campaign.enabled:\n                diffs=', '            if spec["control_compare"]:\n                diffs='),
('            yearly=[]\n            for y in range', '''            with (directory/"progress_yearly.csv").open() as f:
                memory_rows={int(row["year"]):row for row in csv.DictReader(f)}
            blocked_year=defaultdict(set)
            for block in campaign.cash_blocks:blocked_year[block["year"]].add(block["project_id"])
            yearly=[]
            for y in range'''),
('crew=sy[y]["base_jobs"],residents=', 'blocked_sites=len(blocked_year[y]),current_rss_kib=memory_rows[y]["current_rss_kib"],peak_rss_kib=memory_rows[y]["peak_rss_kib"],crew=sy[y]["base_jobs"],residents='),
('place=place,inventory_checks=checks,settlement=settlement,runtime_seconds=', 'family_price_table=families,peak_rss_kib=chunks.memory()[1],place=place,inventory_checks=checks,settlement=settlement,runtime_seconds='),
])
f=p/"run_fast.py"
f.write_text(f.read_text().replace('"continuation_scenario.json"','"plumbing_settings.json"').replace('"continuation_kt_20261227"','"runs"'))
