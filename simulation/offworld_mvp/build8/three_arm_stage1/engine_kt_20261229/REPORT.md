# Engine WD + J + X — EXPERIMENTAL NONCANON

All 90 bodies, 20 sponsors, 2026–2226. All authored values PLACEHOLDER. D and S off. Arrivals remain free; no Earth debit. Institutional wages go to households via existing payroll and levy; site assets include idle commissioned sites. Each sponsor pays its proportional share to the available budget and currency denomination; no reallocation or borrowing. Opening population sets job demand, with payment after mine decisions and before local household spending. Budget credits are actual inflows, not accounting profit; owner distributions are separate from public subsidies and other inflows.

Earth-v4 2026, 80 economies: CERTIFICATION_METROLOGY, COMPUTE, MEDICINE; jobs per resident 0.041246745661499359, wage 0.004. All types use the common Earth rate rather than invented type differences. See hashed engine_settings.json for source-file hashes and aggregates.

|run|wd|scale|residents_2050|residents_2100|residents_2150|residents_2200|residents_2226|bodies_2226|arrivals|departures|both|institutional_job_years|unfunded_job_years|wages_paid|sponsor_budget_credits|sponsor_all_debits|sponsor_owner_distributions|sponsor_public_subsidies|sponsors_unable_to_pay|mine_starts|cash_blocked_site_years|max_price_ratio|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|G0|False|0|3287.433|7018.174|10416.668|14503.563|16913.216|56|22478.349|17942.474|3532|0.000|0.000|0.000|3432.243|3554.668|1387.682|1559.812|0|605|16160|61.491|
|G1|True|0|3296.247|7559.931|11634.478|16073.759|18460.237|56|17568.587|11679.667|25|0.000|0.000|0.000|3432.243|3554.668|1387.682|1559.812|0|605|16160|61.491|
|G2|True|0.5|3297.361|8095.890|13206.513|19248.549|21443.626|56|18895.286|10120.981|15|44322.828|795.102|177.291|3547.990|3847.707|1565.237|1565.347|1|533|15279|62.785|
|G3|True|1.0|3298.328|8597.881|14425.063|20961.157|23442.410|56|19915.233|9380.337|19|87369.878|10109.408|349.480|3600.595|4072.500|1577.999|1551.925|9|583|14223|68.590|
|G4|True|2.0|3293.699|8876.818|14770.487|18268.514|20240.819|53|16610.362|5510.564|13|141224.972|46632.919|564.900|3267.264|3918.670|1774.616|1192.981|11|391|8652|63.341|

WD does not completely stop simultaneous churn (25 body-years vs 3532) and gains 1547.021 residents relative to G0.

Funded non-mining work at the central scale grows settlements relative to WD alone, reaching 23442.410 residents at 349.479511 model currency wages over the full clock.

G0 exact W1 and M1 gates passed; S0 exact Step 4 replay preserves inherited global money failures (no tolerance). See engine_checks.json and strict_money_failures.csv. Ceres equivalence 8,798 transactions and 290 events in all seven runs. All body and sponsor cash bridges and population identities exact.

Annual data: engine_yearly.csv, mars_ceres_yearly.csv, engine_body_year.csv, sponsor_budget_yearly.csv, sponsor_budget_summary.csv, institutional_payments.csv. First clock year has no campaign callback; no sponsor flows then.

## Code comparison

27 of 32 copied code files are byte-identical; only local_demand.py, migration_report.py, release.py, run_fast.py, supervisor.sh changed. Full SHA-256 per file: code_hashes.csv. Every changed line: code_diff.patch.

Byte-identical: audit_growth.py, audit_market.py, build_targets.py, checkpoint_gate.py, chunk_checkpoint.py, expansion.py, fast_runtime.py, finish.py, frontier.py, growth.py, inventory.py, lifecycle.py, local_export.py, market_report.py, ordered_digest.py, owner_reinvestment.py, resume.sh, run_case.py, run_life.py, run_multi_project.py, run_sweep.py, settlements.py, simple_market.py, study.py, suite.sh, targets.py, verify_output.py.
