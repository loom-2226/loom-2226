# Exact speed comparison
Same VM/environment and inputs as REPRODUCE_SHORT_RUNS.md. From repository root:
```
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
ONLY_RUN=E_R1_K0.5_G0 CONTINUATION_OUTPUT=profile_kt_20261227 /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B -m cProfile -o profile_E.pstats simulation/offworld_mvp/build8/three_arm_stage1/second_projects_kt_20261227/run_continuation.py
ONLY_RUN=E_R1_K0.5_G0 RUN_EQUIVALENCE=1 CONTINUATION_OUTPUT=fast_test_kt_20261227 /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/second_projects_kt_20261227/run_fast.py
```
Use fresh output names and run detached. Profile text and exact comparison are committed. Checkpoint and binary profile remain VM-local; size and SHA in manifest_fast_test.json. Same Python/packages, prior input manifest, recorded control and read-only database.
