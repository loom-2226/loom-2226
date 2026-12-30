from pathlib import Path
import subprocess,json
H=Path(__file__).resolve().parent;root=H.parents[4]
def git(*a):return subprocess.check_output(['git','-C',str(root),*a],text=True)
assert git('rev-parse','--short','HEAD').strip()=='ef7b2b19'
assert git('branch','--show-current').strip()=='experiment/build8-fullclock-stage1-20261018'
assert not git('diff','--cached','--name-only').strip()
for n in json.loads((H/'workfamily_settings.json').read_text())['grid']:
 d=H/'runs'/n
 assert (d/'trade_checks.json').is_file() and (d/'bundle_checks.json').is_file()
skip={'disk_recovery_authorized.py','disk_recovery_compress.py','publish_trade.py','publish3.py','report_trade.py','report_trade_stream.py','report_workfamily.py','ledger_adapter.py','prepare_inputs.py'}
allowed=[p for p in H.glob('*.py') if p.name not in skip and (not p.name.startswith('report_') or p.name=='report_combined.py')]
allowed+=list(H.glob('*_settings.json'))+[H/n for n in ('settings.json','scenario.json','scenario_portfolio.json','region_ladder.json','body_environments.json','.gitignore','suite_combined.sh','README.md','REPORT.md')]
allowed+=list(H.glob('*.csv'))+list((H/'explorer').glob('*/*.csv'))+list((H/'explorer').glob('*/*.md'))
paths=[str(p.relative_to(root)) for p in allowed]
assert all(p.is_file() for p in allowed)
git('add','--',*paths)
assert set(git('diff','--cached','--name-only').splitlines())==set(paths)
print(git('commit','-m','Bundle 11: work and family habitation, physical corrections and freight sensitivity'),flush=True)
print(git('push','origin','HEAD'),flush=True)
