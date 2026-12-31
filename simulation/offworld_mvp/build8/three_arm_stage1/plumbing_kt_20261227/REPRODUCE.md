# Plumbing reproduction
All work is confined to this directory on draft PR #427. Existing source files, the database and the PostgreSQL world are read-only; use the existing VM environment, no installs or downloads.

World and scenario: cloned from Step 6 `discovery_scenario.json`; `plumbing_settings.json` contains all run settings (price multiplier, reserve years, checkpoint mode, clock, checkpoint cadence/chunk rows and the original full-replacement E inputs). The run identity prints the settings SHA-256, effective family price table and recorded control. The separate original `scenario.json`, portfolio, place and settlement settings are unchanged copies required by the inherited runner. The generated world is read categorically through the same study boundary.

From the repository root on the existing VM:

```sh
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
P=simulation/offworld_mvp/build8/three_arm_stage1/plumbing_kt_20261227
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
ONLY_RUN=S0_A0 RUN_EQUIVALENCE=1 CONTINUATION_OUTPUT=control_a0 "$PY" -B "$P/run_fast.py"
bash "$P/run_suite.sh"
"$PY" -B "$P/verify_plumbing.py"
/usr/bin/time -v env ONLY_RUN=E_R1_K1_G1 CONTINUATION_OUTPUT=stress "$PY" -B "$P/run_fast.py"
"$PY" -B "$P/collect_results.py"
```

Run in fresh output directories (the runner opens progress files exclusively). Launch long jobs detached using nohup, poll the progress log every 2–3 minutes. The suite runs each case in a separate Python process and includes the monolithic checkpoint baseline and same-settings 2150 chunked resume. To resume a run, use the same settings, run name and source, a fresh output folder, and `RESUME_CHECKPOINT` pointing to a completed checkpoint. A .tmp is not a valid checkpoint. The progress CSV prefix is recovered from the original case folder; identity verification is exact. The original control hash is compared with a recorded value, not recomputed. Ceres checks the original ordered projection with zero tolerance.

The checkpoints split large kernel append-only record lists and market-envelope records into independent bounded chunks, and pickle the remaining mutable graph once using persistent references to those containers. Lists retain order and container aliases; record-value equivalence is checked through the resumed economic report, raw visible outputs and ordered transaction/event hashes. This is not history archival: the live kernel still keeps its records in RAM. The memory measurement uses Linux VmRSS and process ru_maxrss in KiB, before and after writes, and throughout annual progress. Completed output metrics also include process peak RSS. The first control ran Ceres in the same process; later runs each have their own peak.

Reserve target = retention years × family's scheduled full annual quantity × unit operating cost. Keep the existing reserve first. Withhold additional available payouts to meet the target when possible, from owner distributions first, then financier return, then local reinvestment. The inherited second-operation-year payment from reinvestment account is unchanged. Zero retention follows the original distribution calculation without an additional branch. No new costs, retirement, closure, deposit pricing or feedback.

Only sponsor-visible raw reports, authored inputs, logs and hashes are committed. Private checkpoint state (including any incomplete .tmp) and files exceeding the inherited 25 MB raw output limit are kept on the VM and listed by SHA-256 and byte size. No credentials or database copied. The full replacement case is E (the case previously resumed and killed again at 2175); D is not part of this requested single stress replay.

The ordered-digest output was added during the initial short suite; early runs lack that extra file. The final monolithic and resumed runs contain the exact digest comparison and the retained raw control reports are independently unchanged. Timing and execution identity metadata are not economic results.

VM environment: Python 3.12.3 (GCC 13.3.0), numpy 2.5.3, numba 0.68.0, spiceypy 6.0.3, psycopg 3.3.6. No system changes. The original frozen SQLite database remains external to this folder; SHA-256 recorded before and after each run. The world is the existing PostgreSQL dataset indicated by the run identity, not copied or exported.

After the stress run's OOM kill, the independent database SHA-256 was rechecked. The partial checkpoint diagnosis is reproducible without loading the core object graph:
```sh
"$PY" -B "$P/inspect_checkpoint.py" "$P/stress/E_R1_K1_G1/checkpoint_2175.tmp"
sha256sum data/LOOM_2226.sqlite3
```
The failed run has 150 actual annual progress rows (2026–2175), converted to `stress_partial_yearly.csv` by differencing consecutive cumulative project-start counts. Population, operating sites and blocks were not produced for that incomplete run, and are explicitly marked NOT_RECORDED, not zero. `stress_oom_evidence.txt` is the kernel's read-only journal evidence. No credentials are included; the PGSERVICEFILE path is configuration provenance only.
