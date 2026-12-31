"""Post-grid S0 step-4 controls, sequential and exact. Never concurrent with an N run."""
from pathlib import Path
import csv,gzip,hashlib,json,os,shlex,shutil,subprocess,sys,time
from fractions import Fraction as F
H=Path(__file__).resolve().parent
PY=sys.executable
ROOT=H.parents[4]
NAMES=('S0_A0','S0_C')
REFERENCE=H.parent/'growth_kt_20261229'/'runs'
EXPECTED='e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde'
def read(path):return json.loads(path.read_text())
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def csvrows(path):
    opener=gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt',newline='') as f:return list(csv.DictReader(f))
def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def idle():
    # No competing simulation workers. The report's parent shell is not a worker.
    command=subprocess.check_output(['ps','-eo','pid,args'],text=True)
    running=[]
    for line in command.splitlines()[1:]:
        try:pid,args=line.strip().split(None,1);parts=shlex.split(args)
        except ValueError:continue
        if not parts or not Path(parts[0]).name.startswith('python'):continue
        if any(Path(x).name in ('run_fast.py','run_case.py','run_life.py','run_sweep.py','run_multi_project.py') for x in parts[1:]):running.append(pid)
    assert not running,('simulation active',running)
def source_guard():
    # S0 uses the inherited control campaign, which has no LocalEconomy field.
    # Correct a report-export guard in the copied final engine only after all N workers exit.
    p=H/'run_fast.py';text=p.read_text()
    bad='if hasattr(campaign.local,"workfamily_rows"):'
    good='if hasattr(getattr(campaign,"local",None),"workfamily_rows"):'
    if bad in text:
        assert text.count(bad)==1
        corrected=text.replace(bad,good)
        compile(corrected,str(p),'exec')
        p.write_text(corrected)
        print('S0 export guard: control campaign without LocalEconomy; no N-case logic changed.',flush=True)
    else:assert good in text
def run(args,env=None,log=None):
    if log is None:subprocess.run([PY,'-B',*args],cwd=H,env=env,check=True)
    else:
        with log.open('a') as f:return subprocess.run([PY,'-B',*args],cwd=H,env=env,stdout=f,stderr=subprocess.STDOUT).returncode
def start():
    ngrid=read(H/'workfamily_settings.json')['grid']
    for n in ngrid:
        d=H/'runs'/n
        assert read(d/'COMPACT_DONE.json')['audited'] and all(read(d/'trade_checks.json')[k] for k in ('local_payroll_exact','money_exact','inventory_exact','funded_orders_exact'))
    idle()
    source_guard()
    # Record final source identities (all engine modules; no raw history).
    sourcefiles=sorted(p for p in H.glob('*.py') if not p.name.startswith(('report_','publish_','s0_','disk_recovery_')))
    source_before={p.name:digest(p) for p in sourcefiles}
    source_before.update({'s0_control_settings.json':digest(H/'s0_control_settings.json'),'local_demand_settings.json':digest(H/'local_demand_settings.json')})
    env=dict(os.environ,CONTINUATION_SCENARIO='s0_control_settings.json',RUN_EQUIVALENCE='1',PYTHONPATH=f'{ROOT}:{ROOT}/src:{ROOT}/simulation/offworld_mvp/phase3b/kernel')
    env.pop('RESUME_CHECKPOINT',None)
    results=[];residuals=[]
    for name in NAMES:
        idle()
        d=H/'runs'/name;log=H/(name+'.log')
        min_free=int(read(H/'trade_settings.json')['disk_minimum_free_bytes'])
        assert shutil.disk_usage(H).free>=min_free,'S0 disk safeguard'
        if not (d/'COMPACT_DONE.json').exists():
            assert not d.exists() and not log.exists(),('existing incomplete S0; preserve and review',name)
            print('START',name,'final source',time.strftime('%FT%T%z'),flush=True)
            e=dict(env,ONLY_RUN=name)
            status=run(['run_fast.py'],e,log)
            while status:
                print('WORKER',name,'exit',status,flush=True)
                if status not in (-9,9,137):raise RuntimeError((name,status))
                checkpoints=sorted(d.glob('checkpoint_*.pkl'),key=lambda p:int(p.stem.split('_')[-1]))
                assert checkpoints,('no completed S0 checkpoint',name)
                assert shutil.disk_usage(H).free>=min_free
                last=checkpoints[-1]
                subprocess.run(['gzip','-t',str(last)],check=True)
                preserved=H/('interrupted_'+name+'_'+str(time.time_ns()))
                preserved.mkdir();d.rename(preserved/name);d.mkdir()
                old=preserved/name/last.name
                (preserved/'checkpoint.sha256').write_text(digest(old)+'  '+last.name+'\n')
                for child in ('private_history','decision_years'):
                    if (preserved/name/child).exists():shutil.copytree(preserved/name/child,d/child)
                status=run(['run_fast.py','--resume'],dict(e,RESUME_CHECKPOINT=str(old)),log)
            idle()
            db=read(H/'runs'/'database_hashes.json')
            assert db['before']==db['after']==EXPECTED
            (d/'database_hashes_verified.json').write_text(json.dumps(db)+'\n')
            shutil.copyfile(H/'runs'/'equivalence.json',d/'ceres_equivalence.json')
            run(['finish.py',name],env)
            run(['s0_audit_growth.py',name],env)
            run(['audit_market.py',name],env)
            run(['s0_migration_report.py','--one',name],env)
            print('DONE',name,time.strftime('%FT%T%z'),flush=True)
        check=read(d/'bundle_checks.json');growth=read(d/'growth_checks.json');market=read(d/'market_checks.json');parity=read(d/'ceres_equivalence.json')
        assert check['exact_control'] and all(read(d/'exact_control.json').values())
        diff=read(d/'control_comparison.json')
        assert not any(v for k,v in diff.items() if k!='authored_input_metadata')
        assert check['body_money_zero'] and check['population_nonzero']==check['missing_decisions']==0
        assert growth['bodies']==90 and growth['sponsors']==20 and growth['years']==201 and growth['body_years']==90*201
        assert market['demand_residuals']==market['stock_residuals']==market['price_differences']==0
        assert parity['ordered_zero_tolerance'] and parity['transaction_counts']==[8798,8798] and parity['event_count']==290
        assert read(d/'database_hashes_verified.json')['before']==read(d/'database_hashes_verified.json')['after']==EXPECTED
        # Year and exact rational value must reproduce each inherited residual; no tolerance.
        inherited={int(r['year']):F(r['residual']) for r in csvrows(REFERENCE/name/'bundle_strict_money_failures.csv')}
        actual={int(r['year']):F(r['residual']) for r in csvrows(d/'bundle_strict_money_failures.csv')}
        assert actual==inherited,('new or changed global-money residual',name,actual,inherited)
        assert not check['global_money_zero'] and check['nonzero_kernel_callbacks']==len(actual) and F(check['kernel_net'])==sum(actual.values(),F())
        for r in csvrows(d/'bundle_strict_money_failures.csv'):
            residuals.append(dict(run=name,year=r['year'],residual=r['residual'],disposition='FAIL - inherited'))
        results.append(dict(run=name,step4_exact='PASS',reference_exact='PASS',global_money='FAIL - inherited',nonzero_callbacks=len(actual),kernel_net=check['kernel_net'],body_money='PASS',population='PASS',ceres='PASS',market_inventory='PASS',paid_new_jobs='NOT APPLICABLE - legacy control, new economy OFF',funded_orders='NOT APPLICABLE - trade OFF',bodies=90,sponsors=20,years=201,peak_rss_kib=growth['peak_rss_kib']))
        print(name,'step 4 PASS; global money FAIL - inherited',len(actual),check['kernel_net'],flush=True)
    assert all(digest(H/n)==sha for n,sha in source_before.items())
    write(H/'s0_final_source_sha256.csv',[dict(path=n,sha256=sha) for n,sha in source_before.items()])
    write(H/'s0_control_summary.csv',results)
    write(H/'s0_global_money_residuals.csv',residuals)
if __name__=='__main__': start()
