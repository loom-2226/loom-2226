"""Read only the private checkpoint's chunk headers and record types/counts.
Never load the remaining core graph or print any values."""
from pathlib import Path
import json,pickle,sys
import run_case # loads existing source class paths; write guard confines writes
def inspect(p):
    out={"file":p.name,"bytes":p.stat().st_size,"collections":[]}
    with p.open("rb") as f:
        tag,count=pickle.load(f)
        assert tag=="CHUNKED_V1"
        out["declared_collections"]=count
        try:
            for _ in range(count):
                offset=f.tell()
                token,kind,n=pickle.load(f)
                seen=0;typ=None
                while seen<n:
                    batch=pickle.load(f)
                    if typ is None and batch:
                        typ=type(batch[0] if kind is list else batch[0][1]).__name__
                    seen+=len(batch)
                assert seen==n
                out["collections"].append(dict(token=token,kind=kind.__name__,records=n,record_type=typ,bytes=f.tell()-offset))
            out["chunk_prefix_complete"]=True
            out["remaining_core_stream_bytes"]=p.stat().st_size-f.tell()
        except (EOFError,pickle.UnpicklingError):
            out["chunk_prefix_complete"]=False
            out["failure_at_offset"]=f.tell()
    return out
if __name__=="__main__":
    data=inspect(Path(sys.argv[1]))
    print(json.dumps(data,indent=2))
