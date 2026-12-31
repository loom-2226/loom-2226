#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
pid="$1"
while ps -p "$pid" -o stat= | grep -qv '^Z'; do
  sleep 10
done
cases=(M0 M1 M2 M3 S0_A0 S0_C)
for attempt in 1 2 3; do
  if grep -qx COMPLETE suite.log; then break; fi
  name="$(awk '/^START /{n=$2} END{print n}' suite.log)"
  test -n "$name"
  # Retry a killed process only, never conceal an assertion or audit failure.
  if ! grep -Eqi 'killed|signal 9|exit 137' suite.log "$name.log" 2>/dev/null; then
    echo "NOT RESUMING: non-kill failure in $name"; exit 1
  fi
  prefix="interrupted_${name}_${attempt}"
  mkdir "$prefix"
  checkpoint="$(find "runs/$name" -maxdepth 1 -type f -name 'checkpoint_*.pkl' | sort -V | tail -1)"
  if [ -d "runs/$name" ]; then mv "runs/$name" "$prefix/"; fi
  remaining=()
  seen=false
  for c in "${cases[@]}"; do
    if $seen; then remaining+=("$c"); fi
    if [ "$c" = "$name" ]; then seen=true; fi
  done
  if [ -n "$checkpoint" ]; then
    echo "RESUME $name FROM $checkpoint"
    export RUN_EQUIVALENCE=1
    abs="$PWD/$prefix/$name/$(basename "$checkpoint")"
    if ONLY_RUN="$name" RESUME_CHECKPOINT="$abs" "$PY" -B run_fast.py --resume >> "$name.log" 2>&1; then
      cp runs/equivalence.json "runs/$name/ceres_equivalence.json"
      "$PY" -B finish.py "$name"
      "$PY" -B audit_growth.py "$name"
      "$PY" -B audit_market.py "$name"
      echo "DONE $name" >> suite.log
      bash suite.sh "${remaining[@]}" >> suite.log 2>&1 || true
    fi
  else
    bash suite.sh "$name" "${remaining[@]}" >> suite.log 2>&1 || true
  fi
done
grep -qx COMPLETE suite.log
"$PY" -B migration_report.py
# Compress large chart tables losslessly before release; never alter prior files.
"$PY" -B - <<'PY'
import gzip,hashlib,shutil
from pathlib import Path
for p in Path('.').glob('*.csv'):
 if p.stat().st_size>20000000:
  out=Path(str(p)+'.gz')
  with p.open('rb') as a,gzip.GzipFile(str(out),'wb',mtime=0) as b:shutil.copyfileobj(a,b)
  with gzip.open(out,'rb') as a,p.open('rb') as b:assert hashlib.file_digest(a,'sha256').digest()==hashlib.file_digest(b,'sha256').digest()
  p.unlink()
PY
expected=e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde
actual="$(sha256sum ../../../../../data/LOOM_2226.sqlite3 | cut -d' ' -f1)"
test "$actual" = "$expected"
printf '{"before":"%s","after":"%s"}\n' "$expected" "$actual" > database_hashes.json
"$PY" -B release.py
# Only commit the manifest's explicit public files plus the manifest itself.
"$PY" -B - <<'PY'
import csv,subprocess
from pathlib import Path
H=Path.cwd();root=H.parents[4];rel=H.relative_to(root)
assert subprocess.check_output(['git','-C',str(root),'branch','--show-current'],text=True).strip()=='experiment/build8-fullclock-stage1-20261018'
assert not subprocess.check_output(['git','-C',str(root),'diff','--cached','--name-only'],text=True).strip()
files=[str(rel/r['path']) for r in csv.DictReader(Path('manifest.csv').open()) if r['disposition']=='COMMIT']+[str(rel/'manifest.csv')]
subprocess.run(['git','-C',str(root),'add','-f','--',*files],check=True)
staged=subprocess.check_output(['git','-C',str(root),'diff','--cached','--name-only'],text=True).splitlines()
assert set(staged)==set(files) and all(p.startswith(str(rel)+'/') for p in staged)
subprocess.run(['git','-C',str(root),'commit','--only','-m','Test job-pull migration on N3 (strict S0 residuals disclosed)','--',str(rel)],check=True)
print('COMMIT',subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip(),flush=True)
PY
# Existing Git connection only; no credential acquisition or configuration changes.
GIT_TERMINAL_PROMPT=0 git -C ../../../../.. push origin HEAD:experiment/build8-fullclock-stage1-20261018
echo PUBLISHED
