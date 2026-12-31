#!/bin/bash
set -eu
cd "$(dirname "$0")"
test "$(git rev-parse --short HEAD)" = 6b9fed67
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
root="$(git rev-parse --show-toplevel)"
export PYTHONPATH="$root:$root/src:$root/simulation/offworld_mvp/phase3b/kernel"
"$PY" -B test_moneyloop.py
"$PY" -B test_trade.py
"$PY" -B test_workfamily.py
for name in $("$PY" -B -c 'import json;print(" ".join(json.load(open("workfamily_settings.json"))["grid"]))'); do
 if test -f "runs/$name/COMPACT_DONE.json" && test -f "runs/$name/trade_checks.json"; then continue; fi
 free=$(df -B1 --output=avail . | tail -1)
 need=$("$PY" -B -c 'import json;print(json.load(open("trade_settings.json"))["disk_minimum_free_bytes"])')
 if ((free < need)); then echo "PAUSED DISK $name free=$free threshold=$need"; exit 2; fi
 echo "START $name free=$free $(date -Is)"
 export RUN_EQUIVALENCE=1
 if test -f "$name.log"; then echo "STOP existing incomplete log $name"; exit 3; fi
 status=0
 ONLY_RUN="$name" "$PY" -B run_fast.py > "$name.log" 2>&1 || status=$?
 while ((status != 0)); do
   echo "WORKER $name exit $status $(date -Is)" | tee -a "$name.log"
   if ((status != 137 && status != 9)); then echo "STOP $name non-kill failure"; exit "$status"; fi
   checkpoint="$(find "runs/$name" -maxdepth 1 -name 'checkpoint_*.pkl' | sort -V | tail -1)"
   if test -z "$checkpoint"; then echo "STOP $name no completed checkpoint"; exit 4; fi
   test "$(df -B1 --output=avail . | tail -1)" -ge "$need" || exit 2
   gzip -t "$checkpoint"
   prefix="interrupted_${name}_$(date +%s)";mkdir "$prefix";mv "runs/$name" "$prefix/";mkdir "runs/$name"
   sha256sum "$prefix/$name/$(basename "$checkpoint")" > "$prefix/checkpoint.sha256"
   for f in private_history decision_years; do if test -d "$prefix/$name/$f"; then cp -a "$prefix/$name/$f" "runs/$name/"; fi; done
   status=0
   ONLY_RUN="$name" RESUME_CHECKPOINT="$PWD/$prefix/$name/$(basename "$checkpoint")" "$PY" -B run_fast.py --resume >> "$name.log" 2>&1 || status=$?
 done
 cp runs/equivalence.json "runs/$name/ceres_equivalence.json"
 "$PY" -B finish.py "$name"
 "$PY" -B audit_growth.py "$name"
 "$PY" -B audit_market.py "$name"
 if [[ "$name" == P0 ]]; then "$PY" -B baseline_gate.py; fi
 "$PY" -B migration_report.py --one "$name"
 "$PY" -B audit_trade.py "$name"
 echo "DONE $name $(date -Is)"
done
"$PY" -B report_diagnosis.py
"$PY" -B publish_diagnosis.py
