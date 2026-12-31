# Site life, mission cost and capacity

Experimental, noncanon. All scenario values are PLACEHOLDERs. The parent of this folder was PR 427 head 12424558d0deb0217ce8e595b393f0259c176a7e. The copied owner campaign and original O1 evidence are from that tree. Work in a fresh copy of this new folder with the generated runs and logs absent. No source directory or existing simulation inputs need to be changed.

## Environment and commands

Use the existing quantifactus worktree, Python 3.12.3 virtual environment, its established read-only runtime service, local pinned Git objects, Step 4 replay evidence, original price files, original database and the same existing SPICE data as owner reinvestment. The database SHA-256 is recorded in each log and in runs/database_hashes.json. The Git evidence and the live service are required for a full replay. No credentials or checkpoint contents are included.

From the repository root, set these shell variables.

```sh
P=simulation/offworld_mvp/build8/three_arm_stage1/site_growth_kt_20261228
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
sha256sum data/LOOM_2226.sqlite3
nohup bash "$P/suite.sh" X0 S0_A0 S0_C B1 B2 > "$P/controls.log" 2>&1 </dev/null &
nohup bash "$P/continue.sh" > "$P/variants.log" 2>&1 </dev/null &
```

The continuation waits for controls.log to end with COMPLETE. The cases run in separate processes, sequentially. Check the active runs/CASE/progress.log every two to three minutes. Columns are year, cumulative mine starts, elapsed seconds, current and peak RSS in KiB. progress_yearly.csv has every year. Checkpoint memory is measured separately. Only the latest completed checkpoint per case is retained. The .pkl suffix is inherited, and the payload uses chunked pickle inside gzip. It is private to the VM. A replacement is written before the previous checkpoint is dropped.

If interrupted, preserve the partial run by moving only the new run directory into a new interrupted directory under this folder. Set CASE and CHECKPOINT to that case and its last complete absolute checkpoint path. Use the same settings and source. Resume from a trusted local checkpoint only.

```sh
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
nohup env ONLY_RUN="$CASE" RESUME_CHECKPOINT="$CHECKPOINT" "$PY" -B "$P/run_fast.py" --resume > "$P/$CASE.resume.log" 2>&1 </dev/null &
```

After that process completes, run `"$PY" -B "$P/finish.py" "$CASE"`. Continue the other cases in order with suite.sh. The source run identity is checked at checkpoint load. The archived raw outputs are ordinary JSON and CSV, gzip-compressed for large files. finish.py verifies the decompressed bytes. The reference comparison in exact.json checks the ordered kernel events and transactions plus recorded economic files. Timing, memory, run name and changing input identity are excluded where applicable.

After all cases finish, run these commands in order.

```sh
"$PY" -B "$P/audit_growth.py" X0 S0_A0 S0_C B1 B2 A1 A2 A3 C1 ALL
"$PY" -B "$P/mechanisms.py"
"$PY" -B "$P/report.py"
sha256sum data/LOOM_2226.sqlite3
"$PY" -B "$P/release.py"
```

The release script hashes public files and the private restart files. The manifest excludes itself. Timing, process memory and compressed checkpoints vary by execution. The comparison with the original recorded control is performed by run_fast.py and never invokes a new original baseline.

## Reading the files

- local_demand_settings.json contains all authored cases and annual family indices. The whole file is hashed in every input identity. REPORT.md prints it. Prices are always the original family price times the existing multiplier times that year's family index.
- growth_yearly.csv counts a body once from its first commissioned mining site or installed local capacity. Mine starts and local starts are separate. Capacity includes idle assets. Extracted, discovered, tranches and starting deposits are cumulative in units of one template extraction of the corresponding family. The starting column counts only deposits revealed by study to date. deposit_identity.csv.gz reconciles each known body and family separately.
- The annual-life test uses full planned extraction against the shared known deposit in project order. Margin is saleable revenue less the inherited site payroll, full extraction operating cost and maintenance. Maintenance uses committed capital including mission, construction, float and subsequent capacity investments. It is paid to the supplier from operating receipts before distribution. Idle mines do not incur operating charges. Discovery follows extraction. Tranches apply once per studied body and family. No retirement or closure is introduced.
- State changes include commissioning. Eligible sites can still lack cash to execute, so operating and blocked are retained separately. For the historical schedule controls the active count uses commissioning or sale. A site's addition is effective in that year's operations. No new mine or mission is created. Jobs use actual capacity and the existing job rule. No housing or local demand parameters change.
- Owner choice compares the inherited further candidate with each of the owner's eligible existing sites on that body. Simple payback uses the incremental quantity times the existing price-cost spread less incremental maintenance, and the inherited share and payback screen. Equal paybacks preserve candidate order, further project first, then project insertion order. One winning option is chosen per owner/body decision. A site addition is paid directly from linked prior-year mine receipts to the supplier. An unchosen expansion does not consume funds. The existing independent return-funded route remains available when no mine-funded capacity addition wins. No extra buyer demand is granted for additional capacity.
- The inherited price table's finite demand per site is unchanged. Production can exceed current sales. The expansion payback forecast assumes the extra output is valued at the quoted margin. It does not guarantee clearance. The maintenance and tranche settings are tested together in A3.
- For A and C runs, use changes, choices, additions, annual, local_body_year, the dated sale records in the raw report and the reconciliation CSVs. A fixed-size retrospective place summary would incorrectly backdate capacity, so it is omitted for these runs. Historical site_lifecycle operating_in_final_year means commission or sale.
- owner_body_conservation and growth_yearly use exact body-account identities, including all new transfers. The inherited kernel diagnostic spans other accounts as well. A nonzero raw diagnostic fails a strict whole-kernel check even if the body accounts balance. No tolerance is used in audit_growth.py. The first clock year has no kernel callback. Original kernel arithmetic and its historical internal checks are retained for comparability.


## Checking and comparing cases

The individual growth_yearly.csv files are the chart series. The root yearly_totals.csv joins the inherited yearly.csv records for every run. In the inherited file projects_started counts mine starts only. In growth_yearly.csv projects_started includes both mine and local starts and mine_starts is separate. In dynamic cases the raw annual.json list includes both the legacy funding observations and mine state counts. Use the latter for end-of-year state. A missing count is zero. The historical scheduled_last_year field has no force in annual-life cases. Use deposit_identity.csv.gz to distinguish discovery from price tranches. The inherited discovered_units field includes both.

mechanisms.csv compares final commissioned mining footprints, independently checks the maintenance debits and expansion cost and receipt sources, and reports the most frequent rejection in the inherited selector. The first run in settings provides the reference footprint. comparison.csv has the totals and deltas. Summary owner_reinvestment_spent counts owner-funded project starts. The annual owner_yearly.csv also includes capacity debits. Aggregate amounts spent on capacity appear in mechanisms.csv.

For the interrupted runs see recovery_evidence. These logs describe the actual execution and are not generated by a clean uninterrupted replay. These are experimental values. The working precision for A or C is the existing demographic precision. Historical schedule controls preserve the original kernel arithmetic. The strict audit compares exact fractions, retains every nonzero callback diagnostic and does not adjust any balance.
