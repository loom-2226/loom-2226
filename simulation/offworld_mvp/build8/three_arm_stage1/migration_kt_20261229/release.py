"""Hash only public files for Git. Restart snapshots remain private on this VM."""
from pathlib import Path
import hashlib,csv,gzip,json
H=Path(__file__).resolve().parent
cfg=json.loads((H/'local_demand_settings.json').read_bytes())
cases=cfg['step6']['runs']
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

e=json.loads((H/'runs/equivalence.json').read_bytes())
assert e['ordered_zero_tolerance'] and e['first_mismatch'] is None
files=[]
for case in cases:
    d=H/'runs'/case['name']
    ident=json.loads((d/'input_identity.json').read_bytes())
    for field,src in [('local_source_sha256','local_demand.py'),('fast_source_sha256','fast_runtime.py'),('owner_source_sha256','owner_reinvestment.py'),('checkpoint_source_sha256','checkpoint_gate.py'),('growth_source','growth.py'),('market_source_sha256','simple_market.py'),('settings_sha256','local_demand_settings.json'),('frontier_source_sha256','frontier.py')]:
        if field in ident:
            possibilities=[digest(H/src)]
            if field=="market_source_sha256":possibilities.extend(digest(f) for f in H.glob("simple_market_*.py"))
            assert ident[field] in possibilities,(case["name"],src)
    assert ident['migration']['sha256']==digest(H/'migration_settings.json')
    assert ident["frontier"]["region_ladder_sha256"]==digest(H/"region_ladder.json")
    if case["market_reference"]:assert all(json.loads((d/'exact_control.json').read_bytes()).values())
    market=json.loads((d/'market_checks.json').read_bytes())
    assert market["demand_residuals"]==market["stock_residuals"]==market["price_differences"]==0
    if case["shared_demand"]:assert market["shared_account_residuals"]==0
    checks=json.loads((d/'growth_checks.json').read_bytes())
    if case["shared_demand"]:assert checks["nonzero_kernel_callbacks"]==0
    assert checks['missing_decisions']==checks['body_money_nonzero']==checks['total_body_money_nonzero']==checks['deposit_nonzero']==0
    assert checks['years']==len(list(csv.DictReader((d/'growth_yearly.csv').open())))
    assert (d/'progress.log').read_text().splitlines()[-1].split()[0]==str(cfg['clock']['end_year'])
    assert len(list(csv.DictReader((d/'checkpoint_memory.csv').open())))==checks['years']//cfg['plumbing']['checkpoint_interval_years']
    for f in [d/'deposit_identity.csv',d/'state_transitions.csv']:
        if not f.exists():continue
        with f.open('rb') as src,gzip.GzipFile(str(f)+'.gz','wb',mtime=0) as z:z.write(src.read())
        with gzip.open(str(f)+'.gz','rb') as z:assert hashlib.file_digest(z,'sha256').hexdigest()==digest(f)
        f.unlink()
for p in sorted(H.rglob('*')):
    rel=p.relative_to(H)
    if not p.is_file() or rel.name in ('manifest.csv','supervisor.log','publication.log') or any(x.startswith(('interrupted','__pycache__','replay_artifacts')) for x in rel.parts):continue
    assert p.suffix not in ('.sqlite3','.db','.tmp')
    private=p.suffix=='.pkl'
    if not private and p.stat().st_size>cfg['step6']['raw_file_limit_bytes']:
        raise ValueError(('large public file, compress first',str(rel)))
    files.append(dict(path=str(rel),bytes=p.stat().st_size,sha256=digest(p),disposition='PRIVATE_RESTART_HASH_ONLY' if private else 'COMMIT'))
with (H/'manifest.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(files[0]))
    w.writeheader()
    w.writerows(files)
print(len(files),sum(x['bytes'] for x in files if x['disposition']=='COMMIT'),sum(x['disposition']!='COMMIT' for x in files))
