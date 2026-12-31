#!/bin/bash
set -e
P=/home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/world_v0_kt_20261228
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
cd /home/ubuntu/LOOM-output/.stage1_three_arm_20261018
sha256sum data/LOOM_2226.sqlite3
echo START_O0_AND_CERES
ONLY_RUN=O0 RUN_EQUIVALENCE=1 "$PY" -B "$P/run_fast.py" > "$P/O0.log" 2>&1
"$PY" -B "$P/verify_owner_control.py"
for name in S0_A0 S0_C O1; do
  echo "START $name"
  ONLY_RUN="$name" "$PY" -B "$P/run_fast.py" --resume > "$P/$name.log" 2>&1
  echo "DONE $name"
done
"$PY" -B "$P/verify_owner.py"
"$PY" -B "$P/inherited_residuals.py"
sha256sum data/LOOM_2226.sqlite3
echo PART_A_REPLAYS_COMPLETE
