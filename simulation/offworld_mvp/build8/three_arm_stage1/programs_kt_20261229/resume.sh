#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PGSERVICEFILE=/home/ubuntu/.config/loom/offworld.pg_service.conf
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
name="$1"
checkpoint="$2"
shift 2
ONLY_RUN="$name" RESUME_CHECKPOINT="$checkpoint" "$PY" -B run_fast.py --resume > "$name.resume.log" 2>&1
"$PY" -B finish.py "$name"
exec bash suite.sh "$@"
