# Local demand — reproduce

Draft PR #427 only. Copy of plumbing at its existing committed head; no frozen file edits. All model settings for this experiment (and per-run settings) are in `local_demand_settings.json`. The existing scenario, portfolio, place and demographic files are unchanged copies. All new numeric settings are PLACEHOLDER; no canon tuning. Inputs and effective family table are printed in every run identity and log. Hidden truth is accessed only through the inherited study boundary. No hidden quantities are used here.

From the existing VM shell, in the repository root:

```sh
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
P=simulation/offworld_mvp/build8/three_arm_stage1/local_demand_kt_20261228
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
nohup env RUN_EQUIVALENCE=1 "$PY" -B "$P/run_fast.py" > "$P/suite.log" 2>&1 &
# Poll the active run's progress.log every 2–3 minutes.
# When it exits:
"$PY" -B "$P/verify_local.py"
sha256sum data/LOOM_2226.sqlite3
```

Use new output directories for a fresh replay (`CONTINUATION_OUTPUT`). The ordered suite contains S0 A0, S0 C, R0 retention zero, R0 retention two, D1, D2, D3, D4. No stress case. The process peak is cumulative across runs in a single process; the annual current RSS records the live working set. Peak RSS is in KiB. Chunked checkpoints retain the original cadence and include the live settlement state. They are private VM state, not committed. The control hash is a recorded comparison, not a fresh original-control recomputation.

R0 uses the exact existing settlement calculation and makes no local-account transfers. S0 compares to the Step 4 economic report, commissioned assets, lifecycle, decisions and blocks. R0 compares 19 retained raw files, economic report fields and annual rows excluding execution timing/identity; ordered kernel digest comparison uses plumbing RET2 and the separately verified equivalent monolithic RET0. The early plumbing S0 outputs did not contain an ordered digest.

## Structural rules

The local demand callback snapshots the previous year-end population, then processes the inherited site callback, completed infrastructure, lagged demand, paid supply, affordable capacity projects, supplier wages, and end-year demography. There is no same-year feedback from population. Capacity is installed using a copied adaptation of the kernel settlement infrastructure method (funded plan, capital transfer, productive capacity, causal event), not by adding fictitious habitat beds. Each construction batch has a distinct project, commitment, asset and decision, with full cash escrow. Ordinary purchases are body/need/year transfers, not projects. No deposits for any need (water represents processing/recycling).

Income is a share of actual extractive proceeds, paid from project cash before distribution; the inherited operating retention rule still applies. Supplier wages are a share of realized local sales, not a subsidy. Settlement investment is a levy on the household's payroll receipts only; no original sponsor reinvestment receipts fund local projects. The household's authored local spending share is taken after the investment levy; the unpaid/unused share is an external purchase outflow. Supplier payroll is available for spending the following year. Unspent supplier earnings remain in supplier accounts. Used capacity (paid delivery) generates local jobs; unutilized capacity produces no paid jobs. Positive gap and affordable complete modules are structural constraints; signed demand minus built and in-flight capacity is separately recorded, including negative values. Job counts are additional to the existing service multiplier.

Housing capacity and founding parameters are untouched; the live causal site job counter includes commissioning or actual operation that year, since a future last sale is unknowable. This differs from the retrospective inherited job interval. Local jobs enter only the departure rule. No extra migration, lifespan, mining costs, housing, delivery of required imports, or closure rules were introduced. Populations are expected-person stocks.

Money is represented at an explicitly authored settlement currency denomination. All real local account inflows and outflows reconcile as exact rational sums of kernel transactions against account balances for every body-year and system-year. No local residual tolerance. The inherited sweep's old whole-kernel residual check is unchanged; it is distinct from this new exact settlement-account balance test.

Outputs: local_body_year.csv, local_need_year.csv, local_yearly.csv, local_capacity_projects.json, local_summary.json; mining-only inherited inventory and five place targets remain separate. Demand-off rows explicitly say false rather than representing demand as modeled. Input identities, annual progress, raw reports, logs and checks are retained. No credentials, hidden world values, database or serialized checkpoints committed. Manifest records every retained/omitted output hash and byte size. Existing VM version: Python 3.12.3, numpy 2.5.3, numba 0.68.0, spiceypy 6.0.3, psycopg 3.3.6 (same plumbing environment).

### Actual execution continuation
After D2 finished, the suite process had only 207 MiB host memory available and was interrupted during D3's 2150 checkpoint write. It was our own process only; no system settings or unrelated processes changed. The last complete checkpoint was 2125; the partial 2150 file is excluded from commits. D3 live state was resumed in a fresh process using the same run identity, and D4 was executed independently. Reproduce the continuation after moving the interrupted D3 directory out of the fresh output path:
```sh
mv "$P/runs/D3" "$P/interrupted_D3"
nohup env ONLY_RUN=D3 RESUME_CHECKPOINT="$PWD/$P/interrupted_D3/checkpoint_2125.pkl" "$PY" -B "$P/run_fast.py" --resume > "$P/D3_resume.log" 2>&1 &
# After completion:
nohup env ONLY_RUN=D4 "$PY" -B "$P/run_fast.py" --resume > "$P/D4.log" 2>&1 &
# After completion:
"$PY" -B "$P/verify_local.py"
"$PY" -B "$P/verify_demand.py"
"$PY" -B "$P/inherited_residuals.py"
"$PY" -B "$P/report_local.py"
"$PY" -B "$P/manifest.py"
```
D3 prefix annual RSS is from the interrupted execution; the resumed suffix is from the fresh process. It is not valid to interpret the overall suite's cumulative peak as an isolated peak for each run. Checkpoint 2125 and other private snapshots are stored on the VM and recorded in the manifest, not in Git. The first interrupted progress log records an attempted year 2150; its partial checkpoint is not used. A clean uninterrupted rerun of D3 was not required by this experiment, so exact resume equality for the new local state has not separately been tested.
