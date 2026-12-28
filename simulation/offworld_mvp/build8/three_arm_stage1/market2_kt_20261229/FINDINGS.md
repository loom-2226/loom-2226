# Market fix findings — EXPERIMENTAL NONCANON, PLACEHOLDER inputs

All eleven runs reached 2226, with all 90 bodies and 20 sponsors considered. No memory kill or restart. No new Earth funds, market counterparties, or memory archive.

|Run|Elasticity|Residents 2100|Residents 2226|Mine starts|Capacity additions|Unsold 2226|Maximum price / original|
|---|---:|---:|---:|---:|---:|---:|---:|
|E0|0|2931|1804|2529|0|4693|15.73 billion|
|N1|1|2891|2608|2302|0|1956|184|
|N2|1|2642|2685|257|5062|32|89|
|N3|1|3152|5031|605|4457|208|61|
|N4|0.5|3419|6164|505|6924|82|763|
|N5|2|3038|3505|339|2059|123|10.21|
|N6|0|3689|1571|442|8252|723|5.24 million|

Displayed values rounded, exact values in comparison.csv and price_ratios_by_decade.csv. N3 beats A3 at 2226 by 388.61717357259577309 but is five residents below at 2100. N4 beats A3 at both snapshots, by 262.259207674756702241 and 1521.520839245598971604 respectively; population is still rising at the last year. N6 exactly reproduces M5. E0 exactly reproduces M3. Exact deltas against both prior runs are in comparison.csv. The more elastic case N5 has far smaller price extremes but fewer paid expansions and residents. N4 is the population winner, not the price-sanity winner. All elastic cases have zero lost demand for lack of buyer funds; E0 has 27565.198487178820703023 cumulative lost units, N6 has 2027.177455045416003135. N4 retains 127091.3788617194749236749077599805356648942 in the Earth account at 2226. No clamp was added.

Supply remains limited by deposits and operating cash. N4 ends with 351 deposit-idle and 21 margin-idle mines; 16197 blocked site-years and 6178 not-affordable candidate rejections. Only 44 mine sites actually operate (commission or sale) in the final year, despite 129 eligible active mines. Higher prices remain possible because the original price rule observes supply offered at operating opportunities, not all inventory held by idle mines. Earth funds are not the binding constraint in N1–N5. Body coverage is 56 in 2226 for all five elastic cases.

## Controls

- E0 33 exact comparisons against M3; N6 33 against M5; M0 29 and M0c 31 against prior verified X0/C1 replays; S0_A0 and S0_C each 29 against prior plus direct Step 4 comparisons. No differences in ordered economic, physical or decision outputs.
- Ceres: 8798 transactions each, 290 events, zero ordered differences.
- 198990 body-year balances, zero residual; 8844 family-year demand and stock identities, zero residual. All 1407 shared-buyer year balances reconcile exactly. No missing decision references in the growth audit. Hidden-field injection rejected.
- Strict global money check: zero in all seven shared-demand cases and M0c. Three disabled controls preserve inherited nonzero callback residuals; M0 15 years net -4E-29, S0_A0 3 years net -4E-28, S0_C 9 years net 6.2E-27. These are not exact conservation passes; no tolerance or correction was introduced in this copy.
- DB before and after: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde.
- Recorded original control (comparison, not recomputation): 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430.
- Highest recorded process peak: N1, 961016 KiB (938.49 MiB). Checkpoint and annual logs retained.

The previous market runner already used earth_market for all shared-demand purchases. The explicit switch preserves that routing while checking the actual shared balance and recording lost-for-funds quantities. M0 and M0c retain legacy per-project buyer endowments. The opening 2026 balance is 100, and the existing funding schedule posts 1000 per year (the first two postings occur at the first callback). Unpaid offers are tracked as both gross requests and unique still-unfilled demand, without removing inventory or changing purchase order.
