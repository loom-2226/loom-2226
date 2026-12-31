#!/bin/bash
set -eu
cd "$(dirname "$0")"
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
"$PY" -B audit_market.py B0
"$PY" -B baseline_gate.py
"$PY" -B migration_report.py --one B0
rm -r -f runs/B0/private_history
echo 'B0 CONTROL COMPLETE'
exec bash supervisor3.sh
