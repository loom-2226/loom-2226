# Market fix — experimental noncanon

New folder only; parent cc5c5557d61a932102c0600d150965ac053f41d4, draft PR 427. All new authored values are PLACEHOLDER. Full inherited body, sponsor and year roster. No install, download, database write, or Earth-v4 demand mapping. Existing VM Python 3.12.3, numpy 2.5.3, numba 0.68.0, spiceypy 6.0.3, psycopg 3.3.6; existing PG service and SPICE inputs. No credentials or internal checkpoints in Git. The source/input identities and public hashes are recorded in each run and manifest.csv.

From repository root, use a fresh copy of this folder without generated outputs:

```sh
P=simulation/offworld_mvp/build8/three_arm_stage1/market2_kt_20261229
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
sha256sum data/LOOM_2226.sqlite3
nohup bash "$P/suite.sh" M0 M0c S0_A0 S0_C E0 N1 N2 N3 N4 N5 N6 > "$P/suite.log" 2>&1 </dev/null &
```

Poll progress.log every two to three minutes; every ten simulated years it records the clock, starts, elapsed seconds and current/peak RSS. Every 25 years an atomic chunked checkpoint is written. On interruption, preserve the incomplete run folder and latest complete checkpoint, move only that new run folder to an interrupted directory within this folder, and call resume.sh with the case name, absolute checkpoint path and remaining cases. A restart never changes the settings or source hash. Raw exports are gzip-compressed with verified decompression.

After the suite:

```sh
"$PY" -B "$P/audit_growth.py" M0 M0c S0_A0 S0_C E0 N1 N2 N3 N4 N5 N6
"$PY" -B "$P/audit_market.py" M0 M0c S0_A0 S0_C E0 N1 N2 N3 N4 N5 N6
"$PY" -B "$P/market_report.py"
sha256sum data/LOOM_2226.sqlite3
"$PY" -B "$P/release.py"
```

Off controls compare the immediate committed parent outputs (which were compared with X0 and C1), plus original Step 4 economic controls and Ceres ordered equivalence. E0 compares M3 including ordered ledger, raw market rows and offers. N6 compares M5 in the same way because the previous shared demand path already had a single Earth buyer and empty private buyer accounts; the explicit switch does not create new funds. The new independent cash reconciliation and physical demand split are supplemental observations rather than mutations of the original market outcomes. All enabled shared-demand cases must have exact whole-kernel callback balance and exact account and demand identities. Old disabled controls retain any inherited whole-kernel residual; this is reported rather than repaired or accepted as exact. The original control hash is compared to the recorded value, not recomputed.

Raw ordered histories, project/family output, account balance and demand/stock reconciliations, settings, public diagnostics and timings remain in runs/. Comparison.csv (lowercase filename comparison.csv) gives run outcomes and deltas versus the committed M3, M5 and A3. price_ratios_by_decade.csv gives exact ratios and rounded display-only values. No change to stock spoilage, buyer inflow, site scheduling, local demand or owner selection. REPORT.md prints the full settings. See prior market folder REPRODUCE.md for inherited external inputs and original source provenance.
