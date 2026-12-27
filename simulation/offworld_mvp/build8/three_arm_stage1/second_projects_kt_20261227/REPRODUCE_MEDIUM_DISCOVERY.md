# Medium discovery cases
Same VM, Python/packages and source inputs as prior REPRODUCE files. From repository root:
```
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
ONLY_RUN=E_R1_K1_G0.5 CONTINUATION_SCENARIO=discovery_scenario.json CONTINUATION_OUTPUT=discovery_E_medium_kt_20261227 /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/second_projects_kt_20261227/run_fast.py
ONLY_RUN=D_R1_K1_G0.5 CONTINUATION_SCENARIO=discovery_scenario.json CONTINUATION_OUTPUT=discovery_D_medium_kt_20261227 /home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B simulation/offworld_mvp/build8/three_arm_stage1/second_projects_kt_20261227/run_fast.py
```
Run separately, detached, with fresh output names. Half annual extraction per operating year is a placeholder, not physical discovery data. Full replacement follows only after these cases. E runtime 56.20492018945515 seconds, D 39.39019596017897 seconds. All raw sponsor-visible outputs included up to 25 MB. Private checkpoints excluded; hash and size in manifest_medium_discovery.json. Database hashes before and after in each case. No economy feedback from derived layers.
