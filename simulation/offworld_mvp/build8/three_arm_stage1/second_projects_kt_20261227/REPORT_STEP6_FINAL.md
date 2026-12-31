# Step 6 results — 16 completed, 2 full-replacement stress cases incomplete
World BUILD7-PERMANENT-RUNTIME-20261009-A; 90 bodies, 20 sponsors, 201 annual cells per body. Derived place/settlement layers do not feed the economy. All discovery values are placeholders: 0 control, 0.25 low, 0.5 medium, 1 full replacement stress. No hidden quantity used.

| Run | first | further | last start | deposits exhausted at end | discovery units | operating 2226 | crew | residents 2226 | settlements | cash-blocked sites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S0_A0 | 56 | 0 | 2138 | 29 | 0 | 0 | 0 | 144.151037862916527857 | 30 | 0 |
| S0_C | 57 | 0 | 2210 | 0 | 0 | 1 | 20 | 447.002724364146432764 | 31 | 4 |
| C_R0_K1 | 57 | 319 | 2225 | 60 | 0 | 2 | 20 | 1208.437699409242074834 | 56 | 24 |
| C_R0_K0.5 | 56 | 705 | 2170 | 68 | 0 | 1 | 20 | 1195.459078044155899500 | 56 | 118 |
| C_R0.5_K1 | 56 | 320 | 2172 | 60 | 0 | 1 | 20 | 1202.760000306797171002 | 56 | 22 |
| C_R0.5_K0.5 | 56 | 694 | 2163 | 67 | 0 | 1 | 20 | 1151.795371249330918083 | 56 | 95 |
| C_R1_K1 | 56 | 326 | 2174 | 61 | 0 | 1 | 20 | 1221.034703638368409064 | 56 | 21 |
| C_R1_K0.5 | 56 | 701 | 2175 | 67 | 0 | 1 | 20 | 1166.242445925247256453 | 56 | 101 |
| E_R1_K1_G0 | 56 | 94 | 2139 | 53 | 0 | 0 | 0 | 590.698527488839961516 | 56 | 12 |
| E_R1_K1_G0.25 | 56 | 150 | 2139 | 0 | 4469/4 | 0 | 0 | 760.251991322357467308 | 56 | 206 |
| A0_R1_K0.5 | 56 | 0 | 2139 | 29 | 0 | 0 | 0 | 145.284255744672447879 | 30 | 0 |
| E_R1_K0.5_G0 | 56 | 224 | 2139 | 62 | 0 | 0 | 0 | 644.012373629389117188 | 56 | 29 |
| D_R1_K1_G0 | 56 | 44 | 2139 | 54 | 0 | 0 | 0 | 301.142147493334955288 | 40 | 12 |
| D_R1_K1_G0.25 | 56 | 62 | 2139 | 0 | 570 | 0 | 0 | 504.296066784645718755 | 55 | 118 |
| E_R1_K1_G0.5 | 56 | 277 | 2150 | 0 | 3946 | 1 | 20 | 1118.230383624747219929 | 56 | 330 |
| D_R1_K1_G0.5 | 56 | 121 | 2139 | 0 | 3965/2 | 0 | 0 | 710.494266468909876824 | 56 | 177 |

Exact money, further projects by family, highest/spread by body and family, every expansion body by owner type, exhausted deposits by name, and sponsor-limit blocks are in run_metrics_all_completed.csv and results_all_completed.json. Yearly chart file yearly_all_completed.csv has 3,216 rows and retains exact rational deposit units alongside decimal chart values. Raw files in each case folder and the previous manifests.

## Stress evidence (not final results)
Both full-replacement cases reached 2175 with 1,501 total projects; both OOM-killed during the checkpoint write. The E restart from 2150 reproduced all 25 subsequent annual counts exactly and was again killed at 2175. Last valid checkpoints 2150; incomplete 2175 temporary files are NOT resumable. No 2226 values claimed. Original abandoned high-discovery attempt ran ~2h30m before OOM; D was not started then. No process remains running.

## Controls and limitations
S0 A0 and S0 C exactly reproduce the retained Step 4 results (only authored identity metadata differs); both derived settlement yearly CSVs match Step 5 byte-for-byte. Ceres 8,798 transactions per side, 290 primary events; zero mismatch on copied optimized code. Recorded control, NOT recomputation: 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430.
Original database before and after: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde.
Completed cases: 16. Missing/duplicate/untraced records: 0. Each target has 18,090 cells; sponsor-visible firewall repeated, 48 place and 48 settlement injections rejected. Moon missing travel time; not invented. The hidden-world schema has water-bearing feature mass/concentration fields (generated_world.py:435–463) but no full quantitative four-family per-body ledger, not used.
A0 enabled had no further starts, but first project timing/settlement changed due earmarking; S0 controls remain exact. Medium E and D ended with no currently exhausted deposits but 330 and 177 cash-blocked sites, respectively. Full replacement is a stress case: each extraction adds the same annual quantity back, so depletion no longer constrains ordinary full-quantity operations. CPU improved on the smaller exact test 69.0 → 39.6 seconds, but VM memory still limited the stress cases; no economic cap or tolerance added. No merge.
