from pathlib import Path
import csv,hashlib,os,subprocess,shutil
N=Path.cwd();R=N.parent
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
rows=[r for r in csv.DictReader((N/'disk_recovery_manifest.csv').open()) if r['action']=='COMPRESS_COMPLETED']
rows.sort(key=lambda r:-int(r['allocated_bytes']))
print('C_START',len(rows),'free',shutil.disk_usage(R).free,flush=True)
total=0;compressed=0
with (N/'disk_recovery_compression_results.csv').open('x',newline='') as log:
    w=csv.writer(log);w.writerow(['path','original_bytes','compressed_bytes','original_sha256','decompressed_sha256','compressed_sha256','result']);log.flush();os.fsync(log.fileno())
    for i,r in enumerate(rows,1):
        p=R/r['path_relative_to_stage1'];out=p.with_suffix(p.suffix+'.zst')
        assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(R.resolve()) and not out.exists()
        h=r['sha256'];size=p.stat().st_size;assert size==int(r['bytes']) and digest(p)==h
        subprocess.run(['zstd','-3','-q','-o',str(out),'--',str(p)],check=True)
        with subprocess.Popen(['zstd','-q','-d','-c','--',str(out)],stdout=subprocess.PIPE) as q:
            restored=hashlib.file_digest(q.stdout,'sha256').hexdigest()
            assert q.wait()==0 and restored==h,('MISMATCH',str(p))
        assert digest(p)==h
        ch=digest(out);cs=out.stat().st_size
        with out.open('rb') as f:os.fsync(f.fileno())
        w.writerow([r['path_relative_to_stage1'],size,cs,h,restored,ch,'VERIFIED_BEFORE_UNLINK']);log.flush();os.fsync(log.fileno())
        p.unlink()
        total+=size;compressed+=cs
        print('C_FILE',i,len(rows),r['path_relative_to_stage1'],size,cs,'free',shutil.disk_usage(R).free,flush=True)
print('C_DONE',len(rows),'original_bytes',total,'compressed_bytes',compressed,'saved_bytes',total-compressed,'free_after_C',shutil.disk_usage(R).free,flush=True)
