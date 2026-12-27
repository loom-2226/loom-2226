"""Record byte-for-byte hashes of public artifacts and private checkpoint files."""
from pathlib import Path
import hashlib,csv,sys,subprocess
H=Path(__file__).resolve().parent
manifest=H/"manifest.csv"
rows=[]
ignore=["*.pkl","*.tmp","__pycache__/","replay_artifacts/"]
for p in sorted(H.rglob("*")):
    if not p.is_file() or p in (manifest,H/".gitignore"):continue
    rel=p.relative_to(H)
    if "__pycache__" in rel.parts or "replay_artifacts" in rel.parts:continue
    size=p.stat().st_size
    if p.suffix in (".sqlite",".sqlite3",".db"):raise AssertionError("Database must not be present")
    if p.suffix in (".pkl",".tmp"):disposition="PRIVATE_CHECKPOINT_HASH_ONLY"
    elif size>25000000:disposition="OVER_25_MB_HASH_ONLY";ignore.append("/"+str(rel))
    else:disposition="COMMIT"
    with p.open("rb") as f:sha=hashlib.file_digest(f,"sha256").hexdigest()
    rows.append(dict(path=str(rel),bytes=size,sha256=sha,disposition=disposition))
(H/".gitignore").write_text("\n".join(ignore)+"\n")
p=H/".gitignore"
rows.append(dict(path=".gitignore",bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),disposition="COMMIT"))
with manifest.open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["path","bytes","sha256","disposition"]);w.writeheader();w.writerows(rows)
print("files",len(rows),"commit",sum(x["disposition"]=="COMMIT" for x in rows),"commit_bytes",sum(x["bytes"] for x in rows if x["disposition"]=="COMMIT"))
print("omitted",[(x["path"],x["bytes"]) for x in rows if x["disposition"]=="OVER_25_MB_HASH_ONLY"])
if "--stage" in sys.argv:
    # An explicit allow-list scoped to these newly created files. No global add.
    files=[str(H/x["path"]) for x in rows if x["disposition"]=="COMMIT"]+[str(manifest)]
    subprocess.run(["git","-C",str(H),"add","-f","--",*files],check=True)
