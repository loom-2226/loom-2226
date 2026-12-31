"""Checkpoint ordered large collections separately, retaining container aliases.
Only checkpoint state is private. No economics or rounding changes."""
import gzip
import pickle, os, resource
from itertools import islice

def memory():
    with open("/proc/self/status") as f:
        current=next(int(line.split()[1]) for line in f if line.startswith("VmRSS:"))
    return current,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

def dump(state,path,chunk_rows,mode):
    start=memory()
    tmp=path.with_suffix(".tmp")
    with gzip.open(tmp,"xb",compresslevel=1) as f:
        if mode=="monolithic":
            pickle.dump(state,f,protocol=5)
        elif mode=="chunked":
            # Only append-only kernel histories and immutable market envelopes.
            # Mutable campaign/project objects and their shared references stay
            # in the single core graph. Lists themselves preserve aliases.
            arrays={}
            for obj in (state["k"],state["k"].state):
                for name,value in vars(obj).items():
                    if (type(value) is list or name=="market_envelopes") and len(value)>=chunk_rows:
                        arrays[id(value)]=value
            # Detached output-only histories are never mutated on a later clock tick.
            c=state["campaign"]
            for obj,names in ((c,("owner_cash","owner_decisions","choices","changes","earmark_rows","maintenance","blocked","selection_decisions","refill_rows","project_rows")),
                              (c.book,("events",)),(getattr(c,"local",None),("rows","need_rows")),(getattr(c,"market",None),("offers","rows"))):
                for name in names:
                    value=getattr(obj,name,None)
                    if type(value) is list and len(value)>=chunk_rows:arrays[id(value)]=value
            for p in c.project_states.values():
                for value in (p.physical,p.realized_outputs,p.buyer_checks,p.return_receipts,p.appropriations):
                    if value:arrays[id(value)]=value
            tokens={key:i for i,key in enumerate(arrays)}
            pickle.dump(("CHUNKED_V1",len(arrays)),f,protocol=5)
            for key,values in arrays.items():
                kind=type(values)
                pickle.dump((tokens[key],kind,len(values)),f,protocol=5)
                itr=iter(values if kind is list else values.items())
                while True:
                    batch=list(islice(itr,chunk_rows))
                    if not batch:break
                    pickle.dump(batch,f,protocol=5)
            class Core(pickle.Pickler):
                def persistent_id(self,obj):
                    return ("collection",tokens[id(obj)]) if id(obj) in tokens else None
            Core(f,protocol=5).dump(state)
        else:raise ValueError(mode)
        f.flush()
        os.fsync(f.fileno())
    end=memory()
    os.replace(tmp,path)
    for old in path.parent.glob("checkpoint_*.pkl"):
        if old!=path:old.unlink()
    return start,end

def load(path):
    with gzip.open(path,"rb") as f:
        header=pickle.load(f)
        if isinstance(header,dict):
            return header
        tag,count=header
        assert tag=="CHUNKED_V1"
        arrays={}
        for _ in range(count):
            key,kind,count=pickle.load(f)
            values=kind()
            while len(values)<count:
                batch=pickle.load(f)
                if kind is list:values.extend(batch)
                else:values.update(batch)
            assert len(values)==count
            arrays[key]=values
        class Core(pickle.Unpickler):
            def persistent_load(self,pid):
                tag,key=pid
                assert tag=="collection"
                return arrays[key]
        return Core(f).load()
