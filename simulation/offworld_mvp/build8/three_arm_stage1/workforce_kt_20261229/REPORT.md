# Workforce w only — EXPERIMENTAL NONCANON

All 90 bodies, 20 sponsors, 2026–2226. D and S off. Authored w and m and free arrivals are PLACEHOLDER. The departure rule is unchanged. P includes current founders; arrivals use inherited expected-person precision. Occupied means at least one expected resident. Housing-limited means available room binds before applying m, including zero room.

|Run|w|m|2050|2100|2150|2200|2226|Bodies 2226|Arrivals|Departures|D/A|Both arrival and departure body-years|Housing-limited body-years|Job-decline after prior arrivals body-years|Max price ratio|Cash-blocked site-years|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|W0|0.50|0|2388.426|3152.010|3803.219|4356.595|5031.491|56|0.000|3440.465|N/A|0|0|0|61.491|16160|
|W1|0.50|0.05|3287.433|7018.174|10416.668|14503.563|16913.216|56|22478.349|17942.474|0.798|3532|2157|2899|61.491|16160|
|W2|0.75|0.05|3155.441|6246.678|8224.397|10778.723|12959.043|56|12748.302|11321.986|0.888|2662|1471|2849|61.491|16160|
|W3|1.00|0.05|3015.773|5842.436|6683.247|7915.251|8542.303|56|6149.885|8480.765|1.379|164|1189|2717|61.491|16160|
|W4|1.00|0.10|3469.561|6639.905|7509.567|9358.433|9743.172|56|9024.171|10714.800|1.187|118|1195|2802|61.491|16160|

At m=0.05, w=1 does not stop simultaneous arrival/departure churn (164 body-years), with a 2226 population cost of 8370.912 residents relative to W1.

## Controls

W0 exact N3 comparison: 33 checks, all match. W1 exact committed M1 comparison: 49 checks, all match. Input and code identities are intentionally new; run labels and memory/time telemetry are not economic data. No economic tolerance.
All seven Ceres equivalence tests: 8,798 transactions, 290 events, ordered zero tolerance. All body money and workforce population identities exact. Hidden-field tripwire rejected in each runner.
S0 exact Step 4 reproduction preserves inherited global residuals; these are FAIL for strict global money, not rounded or waived. See migration_checks.json and strict_money_failures.csv.

## Data

- migration_yearly.csv: annual population, arrivals, departures, simultaneous-arrival/departure counts, occupancy.
- mars_yearly.csv: annual Mars residents, jobs, housing, arrivals.
- migration_summary.csv: snapshot, churn ratios, limits and price/cash metrics.
- arrivals_body_year.csv, housing_limit.csv, job_declines.csv: detailed all-body evidence.
- code_hashes.csv and code_diff.patch: full comparison to migration source.

## Code comparison

27 of 32 copied code files are byte-identical; only local_demand.py, migration_report.py, release.py, run_fast.py, supervisor.sh changed. Full SHA-256 per file: code_hashes.csv. Every changed line: code_diff.patch.

Byte-identical: audit_growth.py, audit_market.py, build_targets.py, checkpoint_gate.py, chunk_checkpoint.py, expansion.py, fast_runtime.py, finish.py, frontier.py, growth.py, inventory.py, lifecycle.py, local_export.py, market_report.py, ordered_digest.py, owner_reinvestment.py, resume.sh, run_case.py, run_life.py, run_multi_project.py, run_sweep.py, settlements.py, simple_market.py, study.py, suite.sh, targets.py, verify_output.py.
