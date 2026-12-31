#!/bin/bash
set -eu
cd "/home/ubuntu/LOOM-output/.stage1_three_arm_20261018"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
run() {
  printf 'BEGIN %s %s\n' "$1" "$(date -u +%FT%TZ)"
  ONLY_RUN="$1" CONTINUATION_OUTPUT="$2" "/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python" -B "/home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/plumbing_kt_20261227/run_fast.py" > "/home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/plumbing_kt_20261227/$2.log" 2>&1
  printf 'END %s %s\n' "$1" "$(date -u +%FT%TZ)"
}
run S0_C control_c
run PRICE2 price2
run RET0 ret0
run RET2 ret2
run RET5 ret5
run MONOLITHIC monolithic
RESUME_CHECKPOINT="/home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/plumbing_kt_20261227/ret0/RET0/checkpoint_2150.pkl" run RET0 resume_ret0
printf 'SHORT_SUITE_COMPLETE\n'
