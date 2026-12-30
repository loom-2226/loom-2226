#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
root="$(git rev-parse --show-toplevel)"
export PYTHONPATH="$root:$root/src:$root/simulation/offworld_mvp/phase3b/kernel"
"$PY" -B test_moneyloop.py
"$PY" -B test_trade.py
for name in M0 M7 M4 M5 M6 M8; do
  if test -f "runs/$name/COMPACT_DONE.json"; then continue; fi
  free=$(df -B1 --output=avail . | tail -1)
  need=$("$PY" -B -c 'import json;print(json.load(open("trade_settings.json"))["disk_minimum_free_bytes"])')
  if ((free < need)); then echo "PAUSED BETWEEN RUNS $name free=$free threshold=$need"; exit 2; fi
  echo "START $name free=$free $(date -Is)"
  export RUN_EQUIVALENCE=1
  # Never resume by overwriting a prior interrupted directory.
  if test -f "$name.log"; then echo "STOP existing incomplete log $name"; exit 3; fi
  status=0
  ONLY_RUN="$name" "$PY" -B run_fast.py > "$name.log" 2>&1 || status=$?
  if ((status != 0)); then
    echo "WORKER exit $status" >> "$name.log"
    if ((status != 137 && status != 9)); then echo "STOP $name non-kill failure"; exit "$status"; fi
    checkpoint="$(find "runs/$name" -maxdepth 1 -name 'checkpoint_*.pkl' | sort -V | tail -1)"
    if test -z "$checkpoint"; then echo "STOP $name no checkpoint"; exit 4; fi
    prefix="interrupted_${name}_$(date +%s)";mkdir "$prefix";mv "runs/$name" "$prefix/";mkdir "runs/$name"
    for f in private_history decision_years; do if test -d "$prefix/$name/$f"; then cp -a "$prefix/$name/$f" "runs/$name/"; fi; done
    ONLY_RUN="$name" RESUME_CHECKPOINT="$PWD/$prefix/$name/$(basename "$checkpoint")" "$PY" -B run_fast.py --resume >> "$name.log" 2>&1
  fi
  cp runs/equivalence.json "runs/$name/ceres_equivalence.json"
  "$PY" -B finish.py "$name"
  "$PY" -B audit_growth.py "$name"
  "$PY" -B audit_market.py "$name"
  if [[ "$name" == M0 ]]; then "$PY" -B baseline_gate.py; fi
  "$PY" -B migration_report.py --one "$name"
  "$PY" -B audit_trade.py "$name"
  echo "DONE $name $(date -Is)"
done
"$PY" -B report_trade.py
"$PY" -B publish_trade.py
