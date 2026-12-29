#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
for name in "$@"; do
  echo START "$name"
  if [ "$name" = F0 ]; then export RUN_EQUIVALENCE=1; else unset RUN_EQUIVALENCE; fi
  ONLY_RUN="$name" "$PY" -B run_fast.py > "$name.log" 2>&1
  "$PY" -B finish.py "$name"
  echo DONE "$name"
done
echo COMPLETE
