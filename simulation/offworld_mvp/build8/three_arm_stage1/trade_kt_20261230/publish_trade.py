"""Only publish code/settings and audited aggregate reports, never raw runs."""
from pathlib import Path
import subprocess,json
H=Path(__file__).resolve().parent
root=H.parents[4]
def git(*args):return subprocess.check_output(['git','-C',str(root),*args],text=True)
assert not git('diff','--cached','--name-only').strip()
assert git('branch','--show-current').strip()=='experiment/build8-fullclock-stage1-20261018'
assert git('rev-parse','--short','HEAD').strip()=='c1eba0c6'
for n in json.loads((H/'trade_settings.json').read_text())['grid']:
 assert (H/'runs'/n/'trade_checks.json').is_file()
allowed=[p for p in H.glob('*.py')]+list(H.glob('*_settings.json'))+[H/n for n in ['settings.json','scenario.json','scenario_portfolio.json','region_ladder.json','habitat_factors.json','.gitignore','suite.sh','README.md','REPORT.md','summary.csv','attribution.csv','top15.csv','mars_ceres_decades.csv','idle_money_decades.csv','binding_2226.csv','chart_ready.csv','investment_summary.csv','investment_totals.csv','trade_routes_top20.csv','mars_exports.csv','investment_host_comparison.csv','settlement_orders_yearly.csv','trade_stock_origin_yearly.csv','settlement_enabled_mines.csv']]
paths=[str(p.relative_to(root)) for p in allowed]
assert all(p.is_file() for p in allowed)
git('add','--',*paths)
assert set(git('diff','--cached','--name-only').splitlines())==set(paths)
print(git('commit','-m','Bundle 10: physical settlement trade, investment and learning fix'),flush=True)
print(git('push','origin','HEAD'),flush=True)
