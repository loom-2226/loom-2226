# Step 6 performance diagnosis
Read-only inspection before changes; profile of an unaltered 280-project E case: 98.761 seconds instrumented, 110,782,213 function calls. Profile wall time is not comparable to unprofiled timings.

Largest cost: lifecycle.py:320–358 creates a dictionary of the entire transaction history at line 342 on EVERY distribution (3,329 calls; 16.364 seconds self, 22.928 cumulative). Frozen methodology.py:421, 956, 1087 scans whole growing record lists for duplicate IDs; lines 929 and 1075 scan global lists for one claim or market. run_multi_project.py:300 repeatedly constructs each operation schedule; expansion.py:46–57 scans all project states for each deposit update. Policy worker subprocesses also wait 10.603 seconds; checkpoint serialization 8.088 seconds.

Exact copy optimizations: restrict distribution lookup to transactions appended by that distribution, index append-only decisions and group histories without altering summation order, cache exact operating year set, index shared deposit mirrors by body and family. No invariant removed. Original files unchanged. Indexes rebuild from checkpoint state.

| Year | projects so far | slow seconds/year | fast seconds/year |
|---|---:|---:|---:|
| 2050 | 49 | 0.086530834 | 0.056157962 |
| 2075 | 207 | 0.488031489 | 0.089627880 |
| 2100 | 260 | 0.388823659 | 0.079302290 |
| 2125 | 279 | 0.176479439 | 0.058437638 |
| 2150 | 280 | 0.080683947 | 0.082388606 |
| 2200 | 280 | 0.064506000 | 0.052867576 |
| 2226 | 280 | 0.068368765 | 0.055637038 |

Same full 90-body, 20-sponsor, 201-year case: 69.01541116274893s → 39.64422015566379s. 20 raw files byte-identical; all other substantive data exactly equal. Differences only elapsed time, output provenance identity/path/hash, and report displaying it. No tolerances. Ceres equivalence 8,798 transactions per side, 290 events, zero mismatch. See fast_comparison.json and fast_test_kt_20261227/equivalence.json.
Project count alone is not a predictor: annual cost also depends on active sites, sales/distributions, and accumulated ledger length. The peak at 2075 (207 total) fell after operations declined even as project count increased to 280.
