# Owner reinvestment — reproduce

Draft PR #427, new folder only, copied from committed local-demand head bb85c1e14e58a395d03d8c091dbc5b3441a6e58d. No frozen files changed. Same 90 bodies, 20 sponsors, 2026–2226, world BUILD7-PERMANENT-RUNTIME-20261009-A. Existing VM Python 3.12.3, numpy 2.5.3, numba 0.68.0, spiceypy 6.0.3, psycopg 3.3.6. No installs/downloads.

All experiment values and cases are authored PLACEHOLDERs in local_demand_settings.json, hashed in each run identity, logged along with actual family prices. Existing D1 input values are inherited unchanged. Owner payback is full commitment / ((unit sale price − unit operating cost) × annual quantity); A=20, B=10 years chosen from the committed D1 first-project paybacks (median 10.15; 53/56 within 20, 27/56 within 10). Null means no test. No prices, wages, reserves, housing, lifecycle or local demand rules are changed.

## Run

In the existing VM from the repository root:

```sh
P=simulation/offworld_mvp/build8/three_arm_stage1/owner_reinvest_kt_20261228
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
nohup bash "$P/suite.sh" > "$P/suite.log" 2>&1 &
# Poll the active run progress.log every 2–3 minutes.
# After completion:
"$PY" -B "$P/verify_owner.py"
"$PY" -B "$P/manifest.py"
```

The suite runs each case in a fresh process, O0 with Ceres equivalence first, O0 exact comparison before the remaining controls S0_A0 and S0_C, then O1–O4. The original control hash is a comparison with the recorded value, not a new original-control replay. O0 checks ordered ledger/events digest and raw economic outputs against committed D1, allowing only timing/memory/run metadata differences. S0 compares full retained Step 4 economics, site commissioning, cash blocks and decision references. Exact local demand, owner-body conservation and funding provenance checks use rational arithmetic.

To resume an interrupted run with the existing chunked checkpoint, move only that newly created partial run directory to a sibling new directory; retain the last complete checkpoint; execute with the same settings, e.g.:

```sh
nohup env ONLY_RUN=O1 RESUME_CHECKPOINT="$PWD/$P/interrupted_O1/checkpoint_2125.pkl" "$PY" -B "$P/run_fast.py" --resume > "$P/O1_resume.log" 2>&1 &
```

Use the actual last completed checkpoint and interrupted run name. No history compaction, swap or resizing. The unchanged checkpoint cadence is every 25 simulated years and logs every ten years including current and peak RSS. Private checkpoint snapshots are excluded from Git; manifest records hashes and sizes. Do not commit the database, credentials or hidden values.

## Decision and scope

An existing owner/body has an annual decision after the inherited study review but before selection. It uses last year-end mine reinvestment account balances, only for the next candidate produced by the existing highest-margin family/known-deposit rules. The old obligatory withdrawal for the second operating year is reserved first, so a new investment cannot steal that year's operating cash. The share applies to the previous year-end balance; a project must be fully affordable separately from this route. If both this route and inherited owner-return funding qualify, use mine reinvestment first. A failed owner payback/share/affordability test does not invalidate an otherwise affordable legacy return-funded project. Funding sources are not combined. The existing one-start sponsor cap and ranking select across the union. No new ranking rule.

Original mine accounts retain their identities. A successful project has a causal linked owner decision; funds transfer from its same-owner/body source mine accounts through the authorized sponsor account immediately into the existing mission and lifecycle funding path. The source receipt lots are consumed FIFO, including the inherited scheduled debit. Each source debit has receipt IDs and amounts; the sponsor bridge must finish at the original balance. The owner account is not the settlement account. The project and authorization keep the existing owner and operator. Neither the owner nor a new project receives a hidden-world quantity.

Yearly compact rejection counts: owner-route reasons from the test in the requested order (payback, affordability, share); union reasons after legacy route fallback and before/after selection, with one no-deposit opportunity per commissioned original body whose found families are exhausted. An eligible candidate losing to another candidate of the same sponsor is annual-start-limit; buyer-endowment failure is other. Owner test rows are detailed because every owner decision must be recorded; the union rejection log is only annual counts. Reinvestment received, old scheduled withdrawals, new owner investment spend and outstanding balance are reconciled exactly. The body boundary includes project cash, mine reinvestment, body earmarks and local household/supplier/investment/construction balances; inter-account transfers within a body cancel. Each year verifies exact net flows against opening and closing balances; the inherited whole-kernel decimal residual diagnostic remains separately reported unchanged.

Output: owner_decisions.json, owner_funding.json, owner_yearly.csv, owner_body_conservation.csv, joined yearly.csv, previous economic and population outputs, per-run logs, progress and checkpoint memory. Files and byte hashes are enumerated in manifest.csv. Omitted private/large files remain on the authorized VM.

## Actual continuation — exact bridge arithmetic

The initial O0 and S0 runs finished exactly. The first O1 attempt stopped at year 2062: the sponsor bridge closing minus opening was `-3E-28` (project named in retained error log). No tolerance was added. The finite-decimal bridge now uses a local context with enough digits to align its actual operands and carry exactly; the assertion of unchanged sponsor balance remains. The rule, amounts, settings, existing lifecycle and frozen kernel are unchanged. The disabled branch is identical. Original code is saved in owner_reinvestment_initial.py; O0/S0 initial identities match that source. Failed O1 checkpoint and progress are in interrupted_O1_arithmetic; original logs are retained. The corrected enabled cases restart from the beginning (not from incompatible checkpoints). Actual continuation command:

```sh
nohup bash "$P/continue.sh" > "$P/suite.log" 2>&1 &
```
