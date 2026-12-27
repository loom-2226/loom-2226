# Step 5 — settlement layer V1

World BUILD7-PERMANENT-RUNTIME-20261009-A; 90 bodies, 20 sponsors, 2026–2226.
Four baselines and sixteen single-setting sweeps. All derived from retained Step 4 output; no economy feedback, no re-simulation, no lifecycle code touched.
Settings SHA256: e5c9fd909bd229b00b87efcb3ff2d3ea3f006168de849cd35190eaedc3f7cbd1. Source commit efba1a84d284abd5c6b5f631132c8ff01227d9c2.

## Approved placeholder settings

- service_multiplier: 0.5 — Placeholder: one service job for every two base jobs.
- founding_residents_per_base_job: 1.5 — Placeholder: workers and some dependants; no measured founder population.
- housing_capacity_per_capital: 100 — Placeholder: 100 residents per model currency committed; Step 4 Ceres capital 0.8973420490819302 gives about 90 capacity. This includes operating float, not measured housing.
- base_birth_rate: 0.02 — Illustrative young-settlement demographic, 0.02 births per resident-year at negligible density.
- base_death_rate: 0.008 — Illustrative young-settlement demographic, 0.008 deaths per resident-year at negligible density.
- birth_crowding_slope: 1.0 — Dimensionless placeholder: halves births per resident-year at capacity.
- death_crowding_slope: 0.004 — Placeholder 0.004 deaths per resident-year maximum additive crowding effect, half at capacity.
- leaving_share: 0.02 — Illustrative share of expected residents in excess of total jobs leaving per year.
- required_import_tonnes_per_person_year: 1 — Illustrative 1 tonne/person-year food and goods, requirements only; no deliveries or binding rule.
- Inherited: {'staff_per_capacity': '4', 'resident_jobs_threshold': '18', 'resident_consecutive_years': 3, 'operating_interval': 'Commissioning to last sale inclusive, unchanged Step 3 rule'}.
- Initial residents 0; occupancy threshold 1 expected resident; sweep factors {'half': '0.5', 'double': '2'}.
- Numerical representation: annual demographic flows rounded to 18 decimal places (ROUND_HALF_EVEN); exact stock residual checks, not tolerances.

Birth rate = 0.02 / (1 + 1.0 × x) births/resident/year; death rate = 0.008 + 0.004 × x/(1 + x) deaths/resident/year; x = resident stock including founders / housing capacity, dimensionless. Baseline equality at 1 of capacity before departures. Sweep equality ratios in individual reports. No clamp.

## Baselines

| Run | 2040 | 2100 | 2226 | Peak (year) | Occupied 2226 | Total import requirement (tonnes) |
|---|---:|---:|---:|---:|---:|---:|
| A0 | 241.342 | 465.299 | 144.151 | 703.973 (2066) | 30 | 69280.462 |
| B | 241.342 | 617.147 | 182.277 | 908.640 (2065) | 30 | 88747.982 |
| C | 241.342 | 974.609 | 447.003 | 1034.553 (2137) | 31 | 149530.619 |
| E | 241.342 | 877.741 | 272.955 | 961.449 (2088) | 31 | 111713.264 |

Nothing binds on imports; nothing is delivered, charged or modeled as shipped.

## 2226 canon comparison

| Run | Model (all) | Matched model | Matched canon | Matched ratio | Full offworld canon (including Earth Orbit) |
|---|---:|---:|---:|---:|---:|
| A0 | 144.151 | 90.107 | 177401192.978 | 5.07929728e-7 | 259285704.758 |
| B | 182.277 | 115.414 | 177401192.978 | 6.50581970e-7 | 259285704.758 |
| C | 447.003 | 299.957 | 177401192.978 | 0.00000169083986 | 259285704.758 |
| E | 272.955 | 185.392 | 177401192.978 | 0.00000104504395 | 259285704.758 |

Each of the twenty case REPORT.md files prints all body comparisons, system totals and detailed settings. Shared/free-space canon figures are not allocated to natural bodies. Missing figures are not zero.

## Sweeps

| Case | Residents 2226 | Difference | Settlements | Difference |
|---|---:|---:|---:|---:|
| C_service_multiplier_half | 407.806 | -39.196 | 31 | +0 |
| C_service_multiplier_double | 510.010 | +63.007 | 31 | +0 |
| C_leaving_share_half | 935.844 | +488.842 | 31 | +0 |
| C_leaving_share_double | 138.063 | -308.940 | 27 | -4 |
| C_housing_capacity_per_capital_half | 358.757 | -88.245 | 31 | +0 |
| C_housing_capacity_per_capital_double | 542.376 | +95.374 | 31 | +0 |
| C_base_birth_rate_half | 197.294 | -249.709 | 29 | -2 |
| C_base_birth_rate_double | 1782.111 | +1335.108 | 31 | +0 |
| E_service_multiplier_half | 257.358 | -15.597 | 31 | +0 |
| E_service_multiplier_double | 290.890 | +17.935 | 31 | +0 |
| E_leaving_share_half | 757.504 | +484.549 | 31 | +0 |
| E_leaving_share_double | 56.879 | -216.077 | 3 | -28 |
| E_housing_capacity_per_capital_half | 218.639 | -54.316 | 31 | +0 |
| E_housing_capacity_per_capital_double | 329.532 | +56.577 | 31 | +0 |
| E_base_birth_rate_half | 103.215 | -169.740 | 29 | -2 |
| E_base_birth_rate_double | 1493.093 | +1220.137 | 31 | +0 |

## Checks

- Original control reported digest: 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430. Original report file SHA256: ab986efbe35b049422b8936631b68b9adfd0710ff8bc912957464926a6cccf03. The saved digest matches the pinned reports and Step 4 identities; original stable hash projection was not saved, so no independent recomputation (no replay).
- Database before: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde. After: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde.
- Cells per case: 18090. Missing traces across cases: 0.
- Expected-stock residuals: ['0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000', '0.000000000000000000'].
- Hidden-field injections rejected: 40; clean views accepted: 40.
- Crew/job source retains Step 3 commissioning-to-last-sale intervals (not measured people or guaranteed uninterrupted work). Some capital includes operating float; calculated capacity is not verified housing.
- Earth population itself is not rerun; signed expected-person transfers are recorded. No income-gap migration, ships, cohorts, local institutions or delivered imports.
