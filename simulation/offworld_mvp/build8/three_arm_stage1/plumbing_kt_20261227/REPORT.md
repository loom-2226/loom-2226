# Plumbing results — full clock, 90 bodies, 20 sponsors
All settings in plumbing_settings.json; SHA-256 e1d5bbd8914032be667ac95f54b5b7e147532c03b60dcd360ec2c364d58bc2a8.

## Price and exact controls
| Family | multiplier 1 | multiplier 2 |
|---|---:|---:|
| Metals | .075 | .150 |
| Organics | .040 | .080 |
| Silicates | .035 | .070 |
| Volatiles | .050 | .100 |

The prices were tested against recorded SOLD quantities and revenue, not merely the displayed table: 5,192 sales at multiplier one (S0 C) and 5,719 at multiplier two. S0 A0 and C match Step 4 exactly in economic report, commissioning, project details, lifecycle, cash blocks, decision references; only authored identity metadata differs. Against Step 6, each S0 and the zero-retention C expansion run have 19 byte-identical raw files plus equal economic report (excluding wall time) and yearly results. Ceres equivalence: 8,798 transactions on each side, 290 primary events, zero mismatch. Recorded control (not recomputed): 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430.

## Checkpoint comparison
The 382-project C run resumed from 2150 reproduced the uninterrupted monolithic run through 2226: 19 raw files identical, annual economic values equal, 56,645 ordered transactions, 34,389 primary events, 11,285 audit/event-log rows, 764 fixed-capital-formation events, zero differences. Streaming ordered hashes are in exact_checks.json. The uninterrupted chunked and monolithic results also match exactly.
Largest observed checkpoint-induced high-water increase: 137,984 KiB monolithic versus 65,152 KiB chunked (134.75 versus 63.625 MiB); whole-run peak 508,180 versus 487,648 KiB. Per-checkpoint evidence in checkpoint_memory_all.csv. The monolithic run includes final ordered digest generation; the checkpoint-specific comparison excludes that post-run work.

## Retention
Same C expansion inputs, zero discovery, share 1, cost share 1, multiplier 1. Reserve definition in authored settings: years × scheduled annual quantity × unit OPEX. Preserve inherited reserve and withhold actual current-sale distributions in owner, financier, local-reinvestment order; keep available cash only. No new cost, closure, money creation, or tolerances. Existing second-operation-year reinvestment payment unchanged.

| Retention years | Starts | Further | Sites operating 2226 | Residents 2226 | Blocked site-years | Unique profitable cash-blocked sites | Peak annual blocked |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 382 | 326 | 1 | 1221.034703638368409064 | 1679 | 21 | 17 |
| 2 | 428 | 372 | 13 | 1748.476745881106452318 | 0 | 0 | 0 |
| 5 | 412 | 356 | 10 | 1718.082818794314358813 | 222 | 222 | 8 |

All 222 five-year blocks occur in operation year two, when the inherited rule uses the reinvestment account rather than operating cash. They have sufficient operating cash but zero reinvestment balance. No change to that rule.

## Stress E, full annual replacement
Same E inputs: 100-year site lifetime, known reserve 50 annual extractions, discovery 1 per successful operating year, share 1, second cost share 1, multiplier 1, retention 0. Reached 2175 with 1,501 starts, 299.020 seconds logged at year end. VM OOM killed the process during checkpoint generation at 5:26.64 wall time. Measured peak 1,432,456 KiB (1,398.8828125 MiB); kernel confirmed anonymous RSS 1,402,852 KiB. Last complete resumable checkpoint 2150; incomplete 2175 .tmp not resumable. No final 2226 estimate or output claimed. The partial annual CSV has year-by-year project starts and memory only; unproduced derived columns are explicitly not recorded.

Inspection of the actual 2175 .tmp found all 10 large collection chunks completely written: 420,735 transactions, 303,150 causal events, 81,158 audit rows, plus 73,490 each of operating cost, extraction, market envelope, market clearing and distribution records. The chunked prefix completed, followed by 42,418,447 bytes of incomplete core pickle. Thus the remaining single mutable campaign/kernel graph and its pickler memo, on top of the already resident histories, are the unresolved peak bottleneck. Exact per-object RAM attribution was not measured. The complete chunks occupied 275,928,813 bytes including headers. No further optimization or system changes attempted.

## Database
Before and after: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde. All completed replays performed the same DB hash check, and the post-OOM independent hash matches. The original control value is a comparison to the recorded hash, not a recomputation. No merge.
