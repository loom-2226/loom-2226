# Owner reinvestment — seven full-clock runs

90 bodies, 20 sponsors, 2026–2226; all completed. Noncanon PLACEHOLDER experiment. The owner decides annually using last-year own-body mine reinvestment receipts, retaining the existing obligatory second-year operating transfer; mine funds are preferred when fully affordable and independently eligible, otherwise existing funding can still qualify. Existing selector, ranking, one-start cap, prices, deposits, life, wages and housing remain unchanged.

Settings SHA-256: `1c1a8d0a45903a0ee3231aa516d1982f1a72ab8eb20cd99c454f1732312fbda1`. A=20 years, B=10 years, PLACEHOLDER: committed D1 first-project paybacks have median 10.15, upper quartile 11.89 years; 53/56 are at most 20, 27/56 at most 10. Annual margin from existing quantity × (price − cost): METALS .0945, ORGANICS .06, SILICATES .054, VOLATILES .08. The full effective settings/price table and individual run settings are in the hashed inputs, per-run identities and logs.

| Run | Share | Max payback | Mines started | Owner-funded | Spent via new route | Stranded end balance | Peak residents (year) | 2226 residents | Operating sites 2226 |
|---|---:|---|---:|---:|---:|---:|---|---:|---:|
| O0 | off | none | 324 | 0 | 0 | 298.3193 | 2795.62 (2105) | 1659.74 | 3 |
| O1 | 1 | none | 819 | 410 | 355.5169842555836129 | 39.2745157444163871 | 3397.79 (2142) | 2343.14 | 1 |
| O2 | 1 | 20 | 818 | 409 | 353.3357051703609549 | 41.4757948296390451 | 3397.47 (2142) | 2345.39 | 1 |
| O3 | 1 | 10 | 505 | 139 | 114.1296992801255232 | 225.7790007198744768 | 3240.55 (2142) | 2072.48 | 5 |
| O4 | 0.5 | 20 | 754 | 349 | 300.4548580483859915 | 86.7880419516140085 | 3144.86 (2144) | 2298.63 | 14 |

All five owner cases retained 56 settlements in 2226. O1 reduces ending stranded cash by 259.0447842555836129 (86.8%) relative to O0, while spending 355.5169842555836129 cumulatively because the new timeline generates additional receipts. This is a counterfactual stock comparison, not an attribution of identical money across runs. Population still falls from peak by 31.0%, 31.0%, 36.0%, 26.9% in O1–4 vs 40.6% O0; finite known deposits and inherited site lives remove base jobs; local paid jobs do not sustain the peak.

| Run | Not affordable | Payback | Share limit | No deposit | Annual start limit | Other |
|---|---:|---:|---:|---:|---:|---:|
| O0 | 14414 | 0 | 0 | 1447 | 31 | 0 |
| O1 | 12425 | 0 | 0 | 2697 | 275 | 0 |
| O2 | 11859 | 576 | 0 | 2697 | 266 | 0 |
| O3 | 7240 | 6566 | 0 | 1768 | 137 | 0 |
| O4 | 7392 | 548 | 4950 | 2364 | 208 | 0 |

Union candidate-year counts after inherited eligibility, plus exhausted owner opportunities; inherited preselector study/quote dispositions remain in the raw economic report. Counts are opportunities, not unique projects. Owner-only reasons separately recorded. Affordability remains largest union rejection count in every case; O3 owner route is predominantly rejected by payback, O4 by the annual share. Known deposit exhaustion increasingly stops otherwise viable sites. Annual-start counts are before selection; the legacy separate cap-only counts measure affordability after the winning commitment. No profitable mining cash-blocked sites in O0–4.

## Checks

- O0: 17 raw files, ordered transaction/event digest, annual economic and local population records equal committed D1 exactly; zero differences.
- S0_A0 and S0_C: zero differences in economic report fields, commissioning, lifecycle, decision references and cash blocks against Step 4. Authored-input metadata changes recorded separately.
- Ceres: 8,798 transactions and 290 events, exactly ordered, no tolerance.
- Seven runs: each 18,090 body-years and 201 annual rows; body/site/reinvestment/settlement/earmark balance conservation exact residual 0, including all new owner flow; local demand accounting also 0. 1,307 owner-funded projects, 4,822 source transfers, zero missing decisions or receipt-scope mismatches.
- Initial O1 failed exact sponsor funding bridge check at 2062, residual -3E-28. Corrected only the enabled bridge to align finite decimals exactly and restarted; all corrected cases finished. Initial controls used the original disabled branch (preserved source); no change to the disabled branch or lifecycle in correction. No fresh post-correction control replay.
- Inherited whole-kernel decimal diagnostic is **not zero**: max absolute O0 5.00E-27, O1 4.00E-27, O2 4.00E-27, O3 4.00E-27, O4 5.00E-27, S0_A0 4.0E-28, S0_C 4.00E-27. Exact signed values and counts are in inherited_kernel_residual_summary.json and yearly CSV; inherited check untouched, no new tolerance.
- Database SHA-256 before and after both `e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde`.
- Comparison to recorded original control, not recomputation: `4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430`.
- Hidden-field injection rejection repeated. No hidden-world values or database committed.

Peak process RSS (KiB): O0 877040, O1 981196, O2 986248, O3 931840, O4 979080, S0_A0 463668, S0_C 527984. Every run reached 2226, no OOM, no swap or resizing. Chunked private checkpoints every 25 years; ten-year logs and annual memory retained. See REPRODUCE.md, run_comparison.csv, runs/yearly_totals.csv, per-run owner_yearly.csv, owner_body_conservation.csv, owner_decisions.json and owner_funding.json. Large/private omitted files listed with SHA-256 and byte size in manifest.csv.
