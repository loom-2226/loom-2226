# Frontier D + S, experimental noncanon

New folder only. Parent 04e50adb199abb56509db41978c9c2363f18bebd on draft PR 427. All authored values are PLACEHOLDER. N5 inputs retained except the new frontier toggles and new identity metadata. No new money, no altered market, no new studies, no new capacity rule, no changes to existing files.

D: the inherited orbital export-node threshold is strictly greater than 1.5 annual same-family units sold at a body; the node persists thereafter. A depot rung has at least one site of the configured depot family with that node and actual positive extraction that year. Only next year's immediately adjacent outward rung receives a single 30% mission-only discount. Original quotes remain available; discounts never compound and do not change construction, operating float or local capacity costs. Each candidate quote and actual start using it is recorded.

S: at the annual project selector (after inherited studies and yearly funding), choose the cheapest unstarted first candidate by existing rank. While that candidate is unaffordable, suppress all project and capacity choices of the sponsor for up to ten annual decisions. On affordability before expiry, refer only the target to the existing selector. After ten holds, release the same target to the normal selector until it changes; no recurring hold on an unchanged expired target. No cash transfer or artificial account is created. Study costs still occur under existing rules; site operations and local demand continue. A target is an unstarted, priced, positive study candidate, not an unstudied body. This deliberately does not introduce a fresh study stream.

The ladder covers the full 90-body roster. Empty categories are observed from committed-equivalent findings, quote availability, started/commissioned assets and target logs. A body with a positive eligible study but never observed as a target is not proven unaffordable in every year. All public decisions link to study or start references; no hidden world values are added.

Existing VM Python 3.12.3, inherited numpy/numba/spiceypy/psycopg environment unchanged. From repo root, on fresh output directory:

    P=simulation/offworld_mvp/build8/three_arm_stage1/frontier_kt_20261229
    PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
    sha256sum data/LOOM_2226.sqlite3
    nohup bash "$P/suite.sh" F0 S0_A0 S0_C F1 F2 F3 > "$P/suite.log" 2>&1 </dev/null &

Poll progress.log every 2–3 minutes. Chunked checkpoint every 25 years; elapsed, project count, current and peak memory every 10 years. If interrupted preserve the run directory and its latest complete checkpoint, move that directory into an ignored interrupted folder here, then call resume.sh with case, checkpoint absolute path, remaining cases. Never commit pickle checkpoints or credentials.

    "$PY" -B "$P/audit_growth.py" F0 S0_A0 S0_C F1 F2 F3
    "$PY" -B "$P/audit_market.py" F0 S0_A0 S0_C F1 F2 F3
    "$PY" -B "$P/frontier_report.py"
    sha256sum data/LOOM_2226.sqlite3
    "$PY" -B "$P/release.py"

F0 compares ordered kernel digest, raw economic and market histories, inventory, all annual economic outputs and full report against committed N5, excluding only wall time and run label. The new input identity necessarily includes the ladder and switches; it is not the N5 metadata hash. S0 compares Step 4 economic results and immediate parent outputs. The original historical control hash is a recorded comparison, not a recomputation. Inherited S0 residuals, if present, are reported exactly and are not silently treated as zero. S0 observational shortfall differences are exposed in control_logging_residuals.csv, not treated as exact. The first report-audit attempt stopped on those discrepancies; the independent output audit was then revised to report rather than conceal the unchanged control-only differences. No simulations were rerun or changed. Hash manifest includes size/hash of private checkpoints only; public outputs compressed with verified lossless decompression.
