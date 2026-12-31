#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
for name in "$@"; do
  echo START "$name"
  export RUN_EQUIVALENCE=1
  ONLY_RUN="$name" "$PY" -B run_fast.py > "$name.log" 2>&1
  cp runs/equivalence.json "runs/$name/ceres_equivalence.json"
  "$PY" -B finish.py "$name"
  "$PY" -B audit_growth.py "$name"
  "$PY" -B audit_market.py "$name"
  echo DONE "$name"
done
echo COMPLETE
