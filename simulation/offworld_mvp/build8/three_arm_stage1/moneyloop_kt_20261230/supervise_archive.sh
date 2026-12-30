
#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
first_pid="$1"
while ps -p "$first_pid" -o stat= | grep -qv '^Z'; do
  if ! kill -0 "$first_pid" 2>/dev/null; then break; fi
  sleep 15
done
for n in H0 L1 L2 L3 L4 L5 L6 L7 L8 L9; do
  if test -f "runs/$n/COMPACT_DONE.json"; then continue; fi
  if test -f "$n.log"; then
    if ! grep -Eq 'WORKER exit (137|9)|[Kk]illed|[Ss]ignal 9' "$n.log"; then echo "STOPPED: inspect $n.log (non-kill failure)"; exit 1; fi
    checkpoint="$(find "runs/$n" -maxdepth 1 -name 'checkpoint_*.pkl' | sort -V | tail -1)"
    if test -n "$checkpoint"; then
      prefix="interrupted_${n}_$(date +%s)"
      mkdir "$prefix"
      mv "runs/$n" "$prefix/"
      mkdir "runs/$n"
      for f in private_history decision_years; do
        if test -d "$prefix/$n/$f"; then cp -a "$prefix/$n/$f" "runs/$n/"; fi
      done
      export RUN_EQUIVALENCE=1
      abs="$PWD/$prefix/$n/$(basename "$checkpoint")"
      echo "RESUMING $n $abs"
      ONLY_RUN="$n" RESUME_CHECKPOINT="$abs" "$PY" -B run_fast.py --resume >> "$n.log" 2>&1
      cp runs/equivalence.json "runs/$n/ceres_equivalence.json"
      "$PY" -B finish.py "$n"
      "$PY" -B audit_growth.py "$n"
      "$PY" -B audit_market.py "$n"
      if test "$n" = H0; then "$PY" -B baseline_gate.py; fi
      "$PY" -B migration_report.py --one "$n"
    else
      echo "STOPPED: no checkpoint for $n"; exit 1
    fi
  else
    bash suite.sh "$n"
  fi
done
if ! test -f REPORT.md; then "$PY" -B report_moneyloop.py; fi
# Archive only this new experiment, on the same machine. No old files removed.
archive=/home/ubuntu/LOOM-output/bundle9-moneyloop-20261230
test ! -e "$archive/runs"
mv runs "$archive/runs"
ln -s "$archive/runs" runs
"$PY" -B - <<'PY'
from pathlib import Path
import csv,hashlib
root=Path('/home/ubuntu/LOOM-output/bundle9-moneyloop-20261230/runs')
with open('raw_manifest.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['path','bytes','sha256'])
    for p in sorted(root.rglob('*')):
        if not p.is_file() or 'private_history' in p.parts or 'equivalence' in p.parts or p.suffix=='.pkl':continue
        with p.open('rb') as h:w.writerow([str(p.relative_to(root)),p.stat().st_size,hashlib.file_digest(h,'sha256').hexdigest()])
PY
echo ARCHIVED_RAW_AND_MANIFEST

