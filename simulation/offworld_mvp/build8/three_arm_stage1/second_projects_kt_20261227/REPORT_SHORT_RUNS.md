# Step 6 — four shorter cases and checkpoint test

All 90 catalog bodies; all 20 sponsors; 2026–2226. No economy feedback from settlement or places. Prior snapshot: f6e90c5010531fc605ec66e34f3284695b2d6707.

Four additional cases completed:
- A0_R1_K0.5: first 56, further 0, residents 145.284255744672447879, settlements 30, runtime 28.920081471093 seconds.
- E_R1_K0.5_G0: first 56, further 224, residents 644.012373629389117188, settlements 56, runtime 69.01541116274893 seconds.
- D_R1_K1_G0: first 56, further 44, residents 301.142147493334955288, settlements 40, runtime 35.62575429864228 seconds.
- D_R1_K1_G0.25: first 56, further 62, residents 504.296066784645718755, settlements 55, runtime 48.91650451067835 seconds.

Both frozen database hashes: e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
Recorded control (not recomputed): 4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430.
Checkpoint resume test A0 from 2050: 23 identical raw output files; 6 differences are runtime values, settlement identity derived from path, and settlement report containing those metadata. All business data matched exactly. No missing files. 8 checkpoints per uninterrupted run.
Checkpoint files may contain internal state and are excluded from Git regardless of size. Manifest records SHA and bytes. E full replacement was killed by OOM before manual stop; D full replacement never started. See stopped_high_cases.json.
