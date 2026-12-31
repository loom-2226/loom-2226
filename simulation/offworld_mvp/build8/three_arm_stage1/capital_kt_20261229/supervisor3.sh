#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
finish_case() {
  local name="$1"
  cp runs/equivalence.json "runs/$name/ceres_equivalence.json"
  "$PY" -B finish.py "$name"
  "$PY" -B audit_growth.py "$name"
  "$PY" -B audit_market.py "$name"
  if [[ "$name" == H0 ]]; then "$PY" -B baseline_gate.py; fi
  "$PY" -B migration_report.py --one "$name"
  # Private output-only history is regenerated into public CSV/JSON above.
  rm -r -f "runs/$name/private_history"
  echo DONE "$name"
}
resume_case() {
  local name="$1" attempt="$2" checkpoint prefix
  checkpoint="$(find "runs/$name" -maxdepth 1 -name 'checkpoint_*.pkl' | sort -V | tail -1)"
  test -n "$checkpoint"
  prefix="interrupted_${name}_${attempt}"
  mkdir "$prefix"
  mv "runs/$name" "$prefix/"
  mkdir "runs/$name"
  # Checkpoint contains absolute history paths; restore only local private shards and past decisions.
  for f in private_history decision_years; do
    if [[ -d "$prefix/$name/$f" ]]; then cp -a "$prefix/$name/$f" "runs/$name/"; fi
  done
  export RUN_EQUIVALENCE=1
  abs="$PWD/$prefix/$name/$(basename "$checkpoint")"
  echo RESUME "$name" "$abs"
  ONLY_RUN="$name" RESUME_CHECKPOINT="$abs" "$PY" -B run_fast.py --resume >> "$name.log" 2>&1
  finish_case "$name"
}
for name in H0 J1 J2 J3 J4 K1 H1 H3 H5 J5 K2 H2 H4 H6 H7 J6 S0_A0 S0_C; do
  if [[ -f "runs/$name/COMPACT_DONE.json" ]]; then continue; fi
  if bash suite.sh "$name"; then
    rm -r -f "runs/$name/private_history"
  else
    for attempt in 1 2 3; do
      if ! grep -Eqi 'killed|signal 9|exit 137' "$name.log"; then echo "FAILED CONTROL OR NON-KILL ERROR $name"; exit 1; fi
      if resume_case "$name" "$attempt"; then break; fi
    done
    test -f "runs/$name/COMPACT_DONE.json"
  fi
done
"$PY" -B report_capital.py
expected=e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
actual="$(sha256sum ../../../../../data/LOOM_2226.sqlite3 | cut -d' ' -f1)"
test "$actual" = "$expected"
printf '{"before":"%s","after":"%s"}\n' "$expected" "$actual" > database_hashes.json
"$PY" -B publish3.py
