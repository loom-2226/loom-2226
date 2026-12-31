# Bundle 9 — close the money loop

All 90 bodies and 20 sponsors, 2026–2226; H0 control. Old AG, LR, WP off. All values PLACEHOLDER.

| Run | Residents | Occupied | Added vs H0 | Idle supplier money |
|---|---:|---:|---:|---:|
|H0|325,756|85|0|9051.235368776307|
|L1|1,164,487|83|838,731|1219.40544571429|
|L2|1,248,918|83|923,162|650.824067011228|
|L3|1,351,135|83|1,025,379|0|
|L4|495,624|84|169,868|13101.929369113937|
|L5|399,342|83|73,586|9910.236753532595|
|L6|2,214,310|85|1,888,554|1335.663777408528|
|L7|1,934,993|84|1,609,237|941.33204430954|
|L8|2,543,718|85|2,217,962|1526.000706855175|
|L9|2,669,968|85|2,344,212|0|

A pays part of current supplier profit and releases 5% of the opening supplier balance after that year’s local purchases; returns are household income, not imputed jobs. B makes intended nonlocal share = 0.2/(1+opening residents/1000); unfulfilled local purchases still leak outside. C allocates 25% of actual physical housing/capacity construction receipts to local payroll, distinct from LC material purchases (25% separately); construction rate is 1500 jobs per currency, equal to the food needs-table wage rate. Existing local needs-table jobs keep their rates. Active runs transact only sale denominations that support exact half-wages. H0 remains unchanged and inherited fractional currency rounding is explicitly reported, not tolerated. See payroll_checks.csv.

## Prior model questions
Q1. H0 investment 37,769; Mercury 20,253 and Venus 14,434 (92%). Both have housing occupancy about 65–66%, below 70% trigger. Their installed/pending capacity covers all modeled needs. Local investment is earmarked for positive capacity gaps or occupied housing growth; it cannot buy consumer goods or create demand. 2226 investment in capacity 3.57 system-wide. capital/local_demand.py:116–125,171–186,324–337.
Q2. J1 6,986,927 to J4 1,033,719. LR replaces annual propulsion-adjusted quote rows with copies of 2026 rows and scales price only, leaving exhaust velocity fixed (capital/capital.py:33–46, growth3.py:54–67, physical_place.py:9–19). Mars pull 0.245 vs 0.825 in 2226; Themis 0.099 vs 0.729. WP divides job equivalents by increased wage (local_demand.py:315–317,347–350; capital.py:47–54), reducing vacancies. Mars J4 wage 0.008178 vs 0.004 start. J1 2226 local jobs 19.35M and payroll 1,745.88; J4 787,348 and 326.12. Separate LR and WP runs on H0 exist, but no AG+LR or AG+WP controls: their conditional individual contributions cannot be isolated.
Q3. Earth commodity buyer is the only general market buyer (simple_market.py:16,25–45,83–92). PR recycles transport receipts to active volatile producers (demand.py:104–109). LC purchases same-body metals/silicates from active mines from housing cash (demand.py:111–133); there is no inter-settlement market order, freight route or general offworld buyer. Local needs are separate service capacity; required imports are not traded goods.

Raw public runs retained outside Git at /home/ubuntu/LOOM-output/bundle9-moneyloop-20261230. Preserve PR #427 unmerged; a later slim branch from its base should copy code, authored inputs, reports and summaries only, with versioned raw-run archives and SHA256 manifest. A later deletion commit alone does not shrink existing Git history. No existing run artifacts deleted.

## Requested final confirmations

All ten runs: LR OFF, propulsion progress ON. Identical SHA256 for the complete quote table in each run and committed H0. Mars, Themis and Davida have the same 2226 exhaust velocity and arrival pull as H0; see quote_controls.csv. Bundle 8 J2, J4, J5 and J6 are compromised by the LR quote defect; do not use them as learning-curve evidence.

Idle supplier AND investment balances by decade: idle_money_decades.csv. All annual values remain in idle_supplier_yearly.csv.

Payroll: payroll_audit_summary.csv reports counts and exact residuals; payroll_exceptions.csv lists every nonzero body-year. Full body-year audit retained with raw runs outside Git. H0 is preserved exactly, including inherited denomination rounding; new active runs require exact equality.

Mars and Ceres: mars_ceres_decades.csv gives population, decadal changes, employment, housing, cash flags and all four needs delivery percentages. Status is still growing if arrivals and annual net growth are positive; binding margin records the limiting jobs/housing/cash condition independently. No positive arrivals is not necessarily zero natural increase.

### Profit return versus idle release

| Run | Current profit returned | Opening balance released | Total returned | 2226 idle supplier |
|---|---:|---:|---:|---:|
|L1|19,184.92|3,576.82|22,761.74|1,219.41|
|L2|22,449.18|1,843.53|24,292.70|650.82|
|L3|25,993.44|0.00|25,993.44|0.00|

A 0.8 captured 81.80% of the A 1.0 population increase above H0. The release is 5% of each opening supplier account, including previously retained profits within the run, not an inherited H0 end balance. Direct and released cash flows are separately measured; causal population contributions cannot be separated without additional runs holding one dial off. Cumulative flows count recirculation, not net new wealth.

Disk: disk_usage.csv reports actual final allocated size and conservative reconstructed peak, not measured peak. Raw public outputs remain on the VM under /home/ubuntu/LOOM-output/bundle9-moneyloop-20261230. No raw run was transferred off the VM. Before any future off-VM relocation, restore and verify hashes; no deletion authorized.
