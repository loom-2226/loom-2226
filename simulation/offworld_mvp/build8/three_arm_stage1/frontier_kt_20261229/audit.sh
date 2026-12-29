#!/bin/bash
set -eu
cd "$(dirname "$0")"
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
"$PY" -B audit_growth.py F0 S0_A0 S0_C F1 F2 F3
"$PY" -B audit_market.py F0 S0_A0 S0_C F1 F2 F3
"$PY" -B frontier_report.py
echo AUDITS_DONE
