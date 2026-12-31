
#!/bin/bash
set -eu
cd "$(dirname "$0")"
PY=/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python
while kill -0 1638939 2>/dev/null && ps -p 1638939 -o stat= | grep -qv '^Z'; do sleep 15; done
for n in H0 L1 L2 L3 L4 L5 L6 L7 L8 L9; do test -f "runs/$n/COMPACT_DONE.json"; done
test -f REPORT.md
test -f raw_manifest.csv
test -L runs
"$PY" -B report_addendum.py
# Explicit allowlist: code, authored settings, derived reports and CSVs; never raw.
test "$(git rev-parse --short HEAD)" = d8e4068e
test "$(git branch --show-current)" = experiment/build8-fullclock-stage1-20261018
test -z "$(git diff --cached --name-only)"
git add -- .gitignore *.py suite.sh resume.sh supervise_archive.sh post_report_publish.sh *_settings.json settings.json scenario.json scenario_portfolio.json region_ladder.json habitat_factors.json database_hashes.json checks.json REPORT.md summary.csv chart_ready.csv top15_plus_mars_ceres.csv mars_delivery_decades.csv idle_supplier_yearly.csv binding_2226.csv payroll_checks.csv attribution.csv payroll_audit_summary.csv payroll_exceptions.csv mars_ceres_decades.csv idle_money_decades.csv profit_return_attribution.csv quote_controls.csv disk_usage.csv raw_manifest.csv
git diff --cached --name-only | awk 'index($0,"simulation/offworld_mvp/build8/three_arm_stage1/moneyloop_kt_20261230/")!=1 || $0 ~ /\/runs\// || $0 ~ /\.gz$/ {bad=1} END{exit bad}'
git diff --cached --stat | tail -2
git commit -m "Bundle 9: paid local circulation, summary results and audits"
git push origin HEAD
echo SUMMARY_PUBLISHED "$(git rev-parse HEAD)"

