"""Checkpoint ordered large collections separately, retaining container aliases.
Only checkpoint state is private. No economics or rounding changes."""
import pickle, os, resource
from itertools import islice

def memory():
    with open("/proc/self/status") as f:
        current=next(int(line.split()[1]) for line in f if line.startswith("VmRSS:"))
    return current,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

def dump(state,path,chunk_rows,mode):
    start=memory()
    tmp=path.with_suffix(".tmp")
    with tmp.open("xb") as f:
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
    return start,end

def load(path):
    with path.open("rb") as f:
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
