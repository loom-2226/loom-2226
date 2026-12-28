# Reproduce the experimental noncanon O1 world

Source: draft PR #427 at eac7fff29b15c63aaac2c84ebb290f1025397821, copied from `owner_reinvest_kt_20261228/`. All corrected runner sources and authored input JSONs are byte-identical copies. The only new behavior is an output join, label, allow-list validation and reader; no economy or lifecycle changes.

## Exact order on the existing VM

From the repository root, use the existing Python environment. No installs, downloads, database writes, system changes or other branch work. The authored run inputs are `local_demand_settings.json`, `scenario.json`, `scenario_portfolio.json`, `settings.json` and `place_settings.json`. The display input is `world_settings.json`. `limitations.json` is hashed in the export identity. `world_identity.json` fixes the original run hash, source commit, display settings hash, limitation hash and generator/schema hashes. Existing Python 3.12.3/Numpy 2.5.3/Numba 0.68.0/SPICE 6.0.3/psycopg 3.3.6 environment as recorded in the source REPRODUCE.md.

Run one command at a time:

```sh
nohup bash /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/world_v0_kt_20261228/verify_replays.sh > /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/world_v0_kt_20261228/verify_replays.log 2>&1 < /dev/null &
```

Poll `verify_replays.log` and the active run's `runs/<name>/progress.log` every 2–3 minutes. It logs every ten simulated years and checkpoints every 25. Wait for PART_A_REPLAYS_COMPLETE. It runs O0 with Ceres, checks D1, then S0_A0, S0_C and O1 in that order. It reconciles owner/body accounts and records exact inherited residuals and the DB hash. No other cases run.

```sh
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/world_v0_kt_20261228/verify_o1_exact.py
```

Stop on any substantive mismatch. The comparator reads all committed O1 records by Git object, compares raw and ordered outputs exactly, and checks the omitted oversized source report against its committed SHA-256 and byte size before comparing it. Excluded columns/paths (only execution timing and RSS) and original/replay hashes are listed in exact_O1.json. Operational checkpoint memory and progress log text are not economic outputs. O0 and both S0 controls compare to the prior retained authority as in the copied runner; corrected Ceres exact proof is retained.

```sh
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/world_v0_kt_20261228/export_world.py
```

Run on a fresh output directory; the generator refuses to overwrite an existing full world. If regenerating, preserve prior outputs by moving only those newly generated world/samples directories within the new folder, then run again. All inputs are local, including the canon comparison columns from the committed S0_C comparison; no hidden database read by the exporter or reader. The shared project/record tables and sample cards are committed; the full `world/` stays on VM, with every file hash and byte size in `world_manifest.csv`. All six targets and subtarget statuses are explicit. The 50-resident threshold is a PLACEHOLDER display label only; original occupancy and economic results remain unchanged.

```sh
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/world_v0_kt_20261228/report_world.py
```

The report tests fifteen briefs, one compare and one year command and rehashes the original database. Sample calls (from this folder, or use absolute script path):

```sh
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B reader.py brief CERES 2050
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B reader.py compare TITAN 2050 2226
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B reader.py year 2226
```

The sample directory is usable with the committed shared files; a year listing requires the complete world. `REPORT.md` holds all 15 printed briefs. `world_checks.json` records exact coverage, reference counts, status counts, aggregate capacity reconciliation and injection rejection. All need rows link installed, pending and newly started capacity; population rows link founding, housing, annual base jobs, local activity and prior population. Formula rows do not pretend to have individual decisions. Flow means sale count, not ship movement. No precise facility positions or live navigation target.

`artifact_manifest.csv` lists SHA-256, bytes and disposition for all replay evidence, including oversized raw reports and private checkpoints kept on the VM. For additional inherited requirements not in Git (including the original retained Step 2 replay evidence and the already configured World Authority service), see source REPRODUCE.md and the copied inputs. The original O1 oversized report is identified in the pinned source manifest; its verified hash was used for comparison. No source database or connection credentials are copied or committed.
