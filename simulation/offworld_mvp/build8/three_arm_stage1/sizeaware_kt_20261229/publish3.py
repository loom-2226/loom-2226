"""Publish only this experiment's manifest-listed, public, checked artifacts."""
import csv,hashlib,subprocess,json,gzip,shutil
from pathlib import Path
H=Path(__file__).resolve().parent;root=H.parents[4];rel=H.relative_to(root)
assert all(json.loads((H/'runs'/'F0'/'bundle_exact_gate_E5.json').read_text()).values())
assert all((H/'runs'/n/'COMPACT_DONE.json').exists() for n in (*json.loads((H/'physical_place_settings.json').read_text())['grid'],'S0_A0','S0_C'))
assert (H/'REPORT.md').exists()
# Keep every public decision artifact, compress it losslessly, then split oversized files.
files=[]
for p in sorted(H.rglob('*')):
    if not p.is_file():continue
    r=p.relative_to(H)
    if r.parts[:2]==('runs','equivalence'):continue
    if any(x.startswith(('interrupted','superseded_D0','private_history','__pycache__','replay_artifacts')) for x in r.parts) or p.suffix in ('.pkl','.tmp') or p.name in ('manifest.csv','C0-supervisor.log','supervisor3.log','place-supervisor.log','habitat-supervisor.log','programs-supervisor.log','sizeaware-supervisor.log'):continue
    if p.stat().st_size>24_000_000:
        original=hashlib.file_digest(p.open('rb'),'sha256').hexdigest(); parts=[]
        with p.open('rb') as f:
            for i in range(10000):
                chunk=f.read(23_000_000)
                if not chunk:break
                q=p.with_name(p.name+f'.part{i:04d}');q.write_bytes(chunk);parts.append(q)
        digest=hashlib.sha256()
        for q in parts:
            with q.open('rb') as z:
                for block in iter(lambda:z.read(1024*1024),b''):digest.update(block)
        assert digest.hexdigest()==original
        index=p.with_name(p.name+'.parts.json');index.write_text(json.dumps(dict(original=p.name,sha256=original,parts=[q.name for q in parts]),indent=2)+'\n')
        p.unlink();files.extend(parts+[index])
    else:files.append(p)
assert all(p.stat().st_size<25_000_000 for p in files)
with (H/'manifest.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['path','bytes','sha256'])
    for p in files:
        with p.open('rb') as x:w.writerow([str(p.relative_to(H)),p.stat().st_size,hashlib.file_digest(x,'sha256').hexdigest()])
files.append(H/'manifest.csv')
assert subprocess.check_output(['git','-C',str(root),'branch','--show-current'],text=True).strip()=='experiment/build8-fullclock-stage1-20261018'
assert subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()=='2669acab6038ab7509500ae41eb9767a6221909a'
assert not subprocess.check_output(['git','-C',str(root),'diff','--cached','--name-only'],text=True).strip()
paths=[str(p.relative_to(root)) for p in files]
for i in range(0,len(paths),200):subprocess.run(['git','-C',str(root),'add','-f','--',*paths[i:i+200]],check=True)
staged=subprocess.check_output(['git','-C',str(root),'diff','--cached','--name-only'],text=True).splitlines()
assert set(staged)==set(paths) and all(p.startswith(str(rel)+'/') for p in staged)
subprocess.run(['git','-C',str(root),'commit','-m','Size-aware programs: crowding and value-first destinations'],check=True)
print('COMMIT',subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip(),flush=True)
import os
subprocess.run(['git','-C',str(root),'push','origin','HEAD:experiment/build8-fullclock-stage1-20261018'],env=dict(os.environ,GIT_TERMINAL_PROMPT='0'),check=True)
print('PUBLISHED',flush=True)
