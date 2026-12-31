# Simple market — experimental noncanon

Only this folder is new. Parent commit 08730f56cb04780d522a6e4fe5dc0250226cc9ef on draft PR 427. All new values are PLACEHOLDER. Read-only original catalog, runtime world, price and Earth funding inputs are used by the inherited campaign. No Earth-v4 demand mapping is added.

Use the existing VM worktree, existing PG service and SPICE inputs. Python 3.12.3, numpy 2.5.3, numba 0.68.0, spiceypy 6.0.3, psycopg 3.3.6. No installation or download. The service configuration is not included. The database and internal checkpoints are not committed. The original recorded control is compared, not recomputed. Each run input identity contains the full authored settings hash, source price hash, world identity, reference and database hash.

From the repository root, in a fresh copy of this folder with generated outputs absent:

```sh
P=simulation/offworld_mvp/build8/three_arm_stage1/market_kt_20261229
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
sha256sum data/LOOM_2226.sqlite3
nohup bash "$P/suite.sh" M0 M0c S0_A0 S0_C M1 M2 M3 M4 M5 > "$P/suite.log" 2>&1 </dev/null &
```

Poll the active runs/CASE/progress.log every two to three minutes. It records year, cumulative mine starts, elapsed seconds, current and peak RSS in KiB. checkpoint_memory.csv tracks each 25-year checkpoint. On interruption move only the new incomplete run directory to a separate interrupted directory in this folder; preserve the last complete trusted checkpoint and use resume.sh with CASE and its absolute checkpoint file, then any remaining case names in order. See suite logs for execution order. The source snapshots simple_market_initial.py and simple_market_pre_affordability.py preserve the exact code hashes of earlier completed controls and market runs. The final implementation adds two owner-observation audit fields and changes affordability-only partial purchases to the existing authored 18 decimal places, rounding down to a payable quantity. No partial purchase occurred in M1 or M2. To recreate their exact source hash, use the indicated snapshot in a separate replay copy. The first M3 attempt failed exact demand reconciliation; see recovery_evidence/README.md. Its final replay uses the corrected representation from the opening year.

After all simulations:

```sh
"$PY" -B "$P/audit_growth.py" M0 M0c S0_A0 S0_C M1 M2 M3 M4 M5
"$PY" -B "$P/audit_market.py" M0 M0c S0_A0 S0_C M1 M2 M3 M4 M5
"$PY" -B "$P/market_report.py"
sha256sum data/LOOM_2226.sqlite3
"$PY" -B "$P/release.py"
```

The control comparisons verify original ordered digests and raw records, excluding runtime and file identity metadata where appropriate. M0/M0c preserve inherited arithmetic; previously observed whole-kernel Decimal residuals remain visible. Exact body balances and the annual market identity are independently checked. The market audit reconstructs production, sales, offers and stock from raw project records. The owner forecast is verified against previous-year market records. No tolerances are used for these audits. The manifest hashes public files and private restart hashes, not checkpoint contents. The original price and flight tables, world service and Step 4 input files retain their prior hashes and provenance. No new hidden-world field is exported.

See REPORT.md, comparison.csv, family_comparison.csv, yearly_totals.csv, each run's market_reconciled.csv and growth_yearly.csv. The per-family resource unit is an authored model unit, not an established physical mass. The off controls have legacy allowances per operating opportunity, therefore the off demand totals depend on the number of actual extraction opportunities. The enabled cases have one independent annual shared pool per family. No new transport, market counterparties, housing, retirement or migration rules.


To recreate the exact recorded source hashes rather than use the final economically equivalent disabled code, in a fresh replay copy preserve the final simple_market.py at a temporary local path, copy simple_market_initial.py into simple_market.py for the first suite segment (M0 M0c S0_A0 S0_C M1), copy simple_market_pre_affordability.py into simple_market.py for M2, and restore the final simple_market.py for M3 M4 M5. Run the same suite command for each segment sequentially, waiting for completion before exchanging these new-copy source files. No existing repository file is changed. This reconstructs the source hashes in the run identities. Timing and RSS remain execution dependent. The preserved first M3 attempt used the pre-affordability source.
