from pathlib import Path
import hashlib,csv,os,subprocess,shutil
R=Path.cwd().parent
N=Path.cwd()
A=[
'trade_kt_20261230/superseded_M0_before_order_fix',
'capital_kt_20261229/runs/J2','capital_kt_20261229/runs/J4','capital_kt_20261229/runs/J5','capital_kt_20261229/runs/J6',
'trade_kt_20261230/superseded_M7_gross_orders',
'local_demand_kt_20261228/interrupted_D3','growth3_kt_20261229/interrupted_B0_reporting_fix',
'capital_kt_20261229/interrupted_H0_pre_final','demand_kt_20261229/interrupted_G0_pre_final',
'site_growth_kt_20261228/interrupted_A2','programs_kt_20261229/interrupted_E4_initial',
'habitat_kt_20261229/superseded_D0_initial','growth3_kt_20261229/interrupted_B1_pre_payroll_fix',
'growth3_kt_20261229/interrupted_B0_pre_payroll_fix','site_growth_kt_20261228/interrupted_prior_X0',
'demand_kt_20261229/interrupted_G1_precision','owner_reinvest_kt_20261228/interrupted_O1_arithmetic',
'market_kt_20261229/interrupted_M3_1','programs_kt_20261229/interrupted_E5_zero_habitat',
'growth3_kt_20261229/interrupted_B2_payroll_order','site_growth_kt_20261228/interrupted_resume_A2']
C=[f'world_v0_kt_20261228/runs/{x}' for x in ('O0','O1')]+[f'owner_reinvest_kt_20261228/runs/{x}' for x in ('O0','O1','O2','O3','O4')]+[f'local_demand_kt_20261228/runs/{x}' for x in ('D1','D2','D3','D4','R0_RET0','R0_RET2')]+['plumbing_kt_20261227/ret0/RET0','plumbing_kt_20261227/ret2/RET2','plumbing_kt_20261227/ret5/RET5','plumbing_kt_20261227/monolithic/MONOLITHIC','second_projects_kt_20261227/discovery_E_medium_kt_20261227/E_R1_K1_G0.5']
B='plumbing_kt_20261227/stress/E_R1_K1_G1/checkpoint_2150.pkl'
SKIP=['plumbing_kt_20261227/stress/E_R1_K1_G1','second_projects_kt_20261227/discovery_D_full_kt_20261227/D_R1_K1_G1','second_projects_kt_20261227/discovery_E_full_kt_20261227/E_R1_K1_G1']
# Keep any record or ambiguous artifact; remove only checkpoint blobs and explicitly derived numeric outputs.
SAFE={'annual.json','cumulative_by_year.csv','growth_yearly.csv','yearly.csv','bundle_yearly.csv','bundle_summary.csv','bundle_sponsor_summary.csv','summary.json','local_summary.json','progress_yearly.csv','checkpoint_memory.csv','local_yearly.csv.gz','local_body_year.csv.gz','local_need_year.csv.gz','migration_body_year.csv.gz','institutional_body_year.csv.gz','housing_growth.csv.gz','owner_yearly.csv','sponsor_budget_year.csv.gz','market_yearly.csv.gz','market_reconciled.csv','earth_account_yearly.csv','deposits_yearly.csv.gz','inventory.csv.gz'}
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def check(p):
    assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(R.resolve()),p
def free():return shutil.disk_usage(R).free
def record(p,action):
    check(p);st=p.stat()
    return (str(p.relative_to(R)),st.st_size,st.st_blocks*512,digest(p),action)
def action(p):
    if any(x in p.parts for x in ('decision_years','private_history','equivalence')):return 'PRESERVE_EVIDENCE'
    if p.name.startswith('checkpoint_') and p.suffix in ('.pkl','.tmp'):return 'DELETE_INVALID_CHECKPOINT'
    if p.name in SAFE:return 'DELETE_INVALID_DERIVED'
    return 'PRESERVE_EVIDENCE_OR_UNCLASSIFIED'
rows=[]
for d in A:
    p=R/d;assert p.is_dir() and not p.is_symlink(),p
    for f in sorted(p.rglob('*')):
        if f.is_symlink():raise RuntimeError(f'symlink {f}')
        if f.is_file():rows.append(record(f,action(f)))
for d in C:
    p=R/d
    assert (p/'summary.json').is_file() and (p/'checks.json').is_file() and (p/'progress_yearly.csv').read_text().splitlines()[-1].split(',')[0]=='2226',p
    for f in sorted(p.glob('checkpoint_*.pkl')):rows.append(record(f,'COMPRESS_COMPLETED'))
for d in SKIP:
    for f in sorted((R/d).glob('checkpoint_*.pkl')):rows.append(record(f,'TEST_ONLY' if str(f.relative_to(R))==B else 'PRESERVE_INCOMPLETE'))
with (N/'disk_recovery_manifest.csv').open('x',newline='') as f:
    w=csv.writer(f);w.writerow(['path_relative_to_stage1','bytes','allocated_bytes','sha256','action']);w.writerows(rows);f.flush();os.fsync(f.fileno())
print('MANIFEST',len(rows),'free_before_A',free(),flush=True)
deleted=0;released=0;kept=0
for path,size,alloc,h,act in rows:
    if act.startswith('DELETE_'):
        p=R/path;check(p);assert digest(p)==h
        p.unlink();deleted+=1;released+=alloc
    elif act.startswith('PRESERVE_EVIDENCE'):kept+=alloc
print('A_DONE',deleted,'allocated_bytes_deleted',released,'preserved_evidence_bytes',kept,'free_after_A',free(),flush=True)
# Test on largest checkpoint, retain original and verified compressed copy.
p=R/B; h=next(r[3] for r in rows if r[0]==B)
out=N/'historical_checkpoint_compression_test_2150.pkl.zst'
assert not out.exists()
subprocess.run(['zstd','-3','-q','-o',str(out),'--',str(p)],check=True)
with subprocess.Popen(['zstd','-q','-d','-c','--',str(out)],stdout=subprocess.PIPE) as q:
    restored=hashlib.file_digest(q.stdout,'sha256').hexdigest()
    assert q.wait()==0 and restored==h and digest(p)==h
print('B_PASS',p.stat().st_size,out.stat().st_size,'sha256',h,'ratio',out.stat().st_size/p.stat().st_size,'free_after_test',free(),flush=True)
