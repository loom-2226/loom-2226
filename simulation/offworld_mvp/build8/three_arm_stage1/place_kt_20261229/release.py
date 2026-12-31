"""Hash only public files for Git. Restart snapshots remain private on this VM."""
from pathlib import Path
import hashlib,csv,gzip,json,difflib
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
    if case['name']=='A0':assert all(json.loads((d/'bundle_exact_gate_G3.json').read_bytes()).values())
    assert json.loads((d/'COMPACT_DONE.json').read_bytes())['audited']
    assert ident['bundle']['sha256']==digest(H/'bundle_settings.json')
    assert ident['engine']['sha256']==digest(H/'engine_settings.json')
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
# Every copied code file is accounted for and the only permitted changes are explicit.
source=H.parent/'engine_kt_20261229'
allowed={'local_demand.py','run_fast.py','migration_report.py','supervisor.sh','release.py'}
code=[];diff=[]
for p in sorted([*H.glob('*.py'),*H.glob('*.sh')]):
    old=source/p.name
    same=digest(old)==digest(p)
    assert same==(p.name not in allowed),p.name
    code.append(dict(file=p.name,engine_sha256=digest(old),growth_sha256=digest(p),byte_identical=same))
    diff.extend(difflib.unified_diff(old.read_text().splitlines(keepends=True),p.read_text().splitlines(keepends=True),fromfile='engine_kt_20261229/'+p.name,tofile='growth_kt_20261229/'+p.name))
assert {p.name for p in source.glob('*.py')}=={p.name for p in H.glob('*.py')}
assert {p.name for p in source.glob('*.sh')}=={p.name for p in H.glob('*.sh')}
with (H/'code_hashes.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(code[0]));w.writeheader();w.writerows(code)
(H/'code_diff.patch').write_text(''.join(diff))
with (H/'REPORT.md').open('a') as f:
    f.write('\n## Code comparison\n\n'+str(sum(x['byte_identical'] for x in code))+' of '+str(len(code))+' copied code files are byte-identical; only '+', '.join(sorted(allowed))+' changed. Full SHA-256 per file: code_hashes.csv. Every changed line: code_diff.patch.\n\nByte-identical: '+', '.join(x['file'] for x in code if x['byte_identical'])+'.\n')
for p in sorted(H.rglob('*')):
    rel=p.relative_to(H)
    if not p.is_file() or rel.name in ('manifest.csv','supervisor.log','publication.log') or any(x.startswith(('interrupted','__pycache__','replay_artifacts')) for x in rel.parts):continue
    assert p.suffix not in ('.sqlite3','.db','.tmp')
    private=p.suffix=='.pkl'
    compact_source=rel.name=='bundle_ledger.csv.gz' and rel.parts[0]=='runs'
    if not private and p.stat().st_size>cfg['step6']['raw_file_limit_bytes']:
        raise ValueError(('large public file, compress first',str(rel)))
    files.append(dict(path=str(rel),bytes=p.stat().st_size,sha256=digest(p),disposition='PRIVATE_RESTART_HASH_ONLY' if private else ('LOCAL_COMPACT_SOURCE_HASH_ONLY' if compact_source else 'COMMIT')))
with (H/'manifest.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(files[0]))
    w.writeheader()
    w.writerows(files)
print(len(files),sum(x['bytes'] for x in files if x['disposition']=='COMMIT'),sum(x['disposition']!='COMMIT' for x in files))
