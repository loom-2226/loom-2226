# Growth bundle + attribution — EXPERIMENTAL NONCANON

All 90 bodies, 20 sponsors, 2026–2226. G3 baseline, WD/J/X on. H/D/M authored values PLACEHOLDER. Existing housing and cash limits remain. See bundle_settings.json. Attribution is computed after the run, with workers allocated proportionately across job types and the actual arrivals split by largest remainder at the inherited population quantum. It does not change results. Empty = fewer than one expected resident.

|Run|2050|2100|2150|2200|2226|Bodies 2226|Arrivals|Departures|Housing-limited body-years|Housing spending|Funded job-years|Unfunded job-years|Sponsors short|Mine starts|Cash-blocked site-years|Max price ratio|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|A0|3298.328|8597.881|14425.063|20961.157|23442.410|56.000|19915.233|9380.337|2432.000|0.000|87369.878|10109.408|9.000|583.000|14223.000|68.590|
|A1|3301.119|9249.762|15490.505|22280.422|25389.962|55.000|21988.431|10461.632|1954.000|59.006|92966.047|10790.765|9.000|602.000|15725.000|69.834|
|A2|3383.544|7580.654|13325.912|15877.786|16154.869|56.000|14414.612|7602.552|3463.000|0.000|78888.619|3435.053|7.000|486.000|12797.000|36.451|
|A3|3927.276|10080.109|16820.981|25709.265|26468.896|55.000|26431.597|12848.261|2555.000|0.000|99989.615|14582.824|8.000|584.000|14875.000|69.787|
|A4|4017.394|10547.036|17627.424|23993.162|28496.017|56.000|29493.589|13057.954|2026.000|185.130|105447.441|11907.501|7.000|476.000|13820.000|36.611|
|A5|4009.544|8790.070|15486.636|18199.449|17745.013|56.000|18634.346|10234.325|3464.000|0.000|88376.613|6503.841|6.000|483.000|12730.000|36.545|
|A6|3932.893|11790.325|18658.013|28307.310|29556.087|55.000|30176.213|15528.245|1913.000|88.625|109548.665|17377.792|8.000|568.000|14712.000|69.834|
|A7|3386.221|8219.275|14432.631|20274.589|24543.374|56.000|22221.968|8829.073|2574.000|143.880|88957.592|7508.139|8.000|486.000|12797.000|36.451|

2226 single-switch growth gains: H 1947.552386213527626048, D -7287.540583533563070122, M 3026.486573593599900652. Removal losses: H 10751.004175757654406285, D -1060.069897328670062668, M 3952.642723324869816893. Interaction: 7367.108681721652809666.

M had the largest single-switch contribution to final population; the all-on interaction and leave-one-out effects are shown separately.
Remaining limits are the existing local housing room and available sponsor/body cash, quantified in yearly and summary CSVs.

A0 exact G3 reproduction; ten Ceres ordered equivalence runs; exact body, global, sponsor and population checks except inherited S0 global residuals. See bundle_checks.json and strict_money_failures.csv. All completed transient output hashes are in per-run audited_raw_manifest.csv; detailed requested data and cash evidence retained.

Data: growth_attribution_yearly.csv, growth_yearly.csv, growth_summary.csv, attribution_ledger.csv.gz, selected_bodies_yearly.csv, largest_bodies.csv, empty_bodies.csv, sponsor_summary.csv.

## Code comparison

27 of 32 copied code files are byte-identical; only local_demand.py, migration_report.py, release.py, run_fast.py, supervisor.sh changed. Full SHA-256 per file: code_hashes.csv. Every changed line: code_diff.patch.

Byte-identical: audit_growth.py, audit_market.py, build_targets.py, checkpoint_gate.py, chunk_checkpoint.py, expansion.py, fast_runtime.py, finish.py, frontier.py, growth.py, inventory.py, lifecycle.py, local_export.py, market_report.py, ordered_digest.py, owner_reinvestment.py, resume.sh, run_case.py, run_life.py, run_multi_project.py, run_sweep.py, settlements.py, simple_market.py, study.py, suite.sh, targets.py, verify_output.py.
