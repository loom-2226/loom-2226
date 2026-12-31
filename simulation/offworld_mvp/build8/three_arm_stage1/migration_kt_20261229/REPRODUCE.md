# Migration M only — EXPERIMENTAL / NONCANON
New folder only, copied from frontier_kt_20261229 at parent 41ce94bd5c3709291f14da47a25b42455a3679d9. N3 settings from committed market2_kt_20261229, D and S disabled. All new authored values PLACEHOLDER; all 90 bodies and 20 sponsors, 2026–2226. P includes current founders before births/deaths; arrivals use existing 18-decimal expected-person flow representation, and exact Fraction stock conservation is independently checked. Arrivals free (PLACEHOLDER), no ships/seats, money or Earth population debit. Only the specified housing/vacancy bound applies. The zero-control original economic files remain unchanged; arrivals are separate in migration_body_year.csv and the combined report.
 
From this folder on quantifactus (existing interpreter only):
 
    nohup bash suite.sh M0 M1 M2 M3 S0_A0 S0_C > suite.log 2>&1 </dev/null &
 
No installs, downloads, system changes or existing-tree edits. Original run guards prohibit writes outside this new directory. Logs and memory samples every 10 years, checkpoint every 25 years. On a kill, preserve interrupted directory and replay from its latest completed checkpoint, including prior logs; no snapshot is exported. See supervisor.sh for automatic retry and publication.
 
M0 compares actual economic bytes, ordered kernel digests, full report and normalized annual records against committed N3. S0 compares Step 4 and committed parent controls without tolerances in the comparison. The inherited two S0 runs already have nonzero global callback residuals in their exact baseline, so exact reproduction cannot also pass strict global conservation. This must be reported as a strict-control failure, not qualified or concealed. M0–M3 require exact global and body accounting.
 
    /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B migration_report.py
    /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B release.py
 
Manifest pins public files; private restart snapshots are hash-only. No credentials or world truth exported. The publication is draft experiment evidence, not a qualification pass if any strict control fails.

Body types copied from the existing public explorer body_catalog.csv; the mapping is included in the hashed migration settings. The housing limit report flags the pre-multiplier housing bound, including zero room. Job decline evidence is observational, not a claim that migration caused a decline.
