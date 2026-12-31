"""Disk-backed append-only reporting rows; mutable model state remains live."""
from pathlib import Path
import gzip,pickle
class History:
    def __init__(self,path,rows):
        self.path=Path(path); self.path.mkdir(parents=True,exist_ok=True)
        self.chunks=[];self.tail=list(rows);self.n=0
    def append(self,row):self.tail.append(row)
    def extend(self,rows):self.tail.extend(rows)
    def __radd__(self,other):return other+list(self)
    def __len__(self):return self.n+len(self.tail)
    def __iter__(self):
        for path,count in self.chunks:
            with gzip.open(path,'rb') as f:yield from pickle.load(f)
        yield from self.tail
    def __getitem__(self,key):
        if isinstance(key,int):
            i=key if key>=0 else len(self)+key
            if i>=self.n:return self.tail[i-self.n]
            for path,count in self.chunks:
                if i<count:
                    with gzip.open(path,'rb') as f:return pickle.load(f)[i]
                i-=count
            raise IndexError(key)
        start,stop,step=key.indices(len(self))
        if start>=self.n:return self.tail[start-self.n:stop-self.n:step]
        from itertools import islice
        return list(islice(iter(self),start,stop,step))
    def flush(self,year):
        if not self.tail:return
        path=self.path/(str(year)+'.pkl.gz')
        with gzip.open(path,'wb',compresslevel=1) as f:pickle.dump(self.tail,f,protocol=5)
        self.chunks.append((path,len(self.tail)));self.n+=len(self.tail);self.tail=[]
def spill(c,directory,year):
    if not getattr(c,'local',None):return
    for owner,names in ((c.local,('rows','need_rows','arrival_rows','inst_rows','inst_payments','sponsor_rows','housing_rows','program_rows','workfamily_rows')),(c,('owner_cash','owner_decisions','choices','changes','maintenance','price_rows'))):
        for name in names:
            obj=getattr(owner,name,None)
            if obj is None:continue
            if not isinstance(obj,History):
                obj=History(directory/'private_history'/name,obj);setattr(owner,name,obj)
            obj.flush(year)

    cap=getattr(c,'capital_records',None)
    if cap is not None:
        for name in ('decisions','payments','funding','loan_years','learning','wages','lender_failures'):
            obj=cap[name]
            if not isinstance(obj,History):
                obj=History(directory/'private_history'/('capital_'+name),obj);cap[name]=obj
            obj.flush(year)

    trade=getattr(c,'trade_records',None)
    if trade is not None:
        for name in ('sales','orders','rent','returns'):
            obj=trade[name]
            if not isinstance(obj,History):
                obj=History(directory/'private_history'/('trade_'+name),obj);trade[name]=obj
            obj.flush(year)

def dump_trade(path,data):
    import json
    with path.open('w') as f:
        f.write('{')
        for i,(key,value) in enumerate(data.items()):
            if i:f.write(',')
            f.write(json.dumps(key)+':')
            if isinstance(value,History):
                f.write('[')
                for j,row in enumerate(value):
                    if j:f.write(',')
                    f.write(json.dumps(row,default=str))
                f.write(']')
            else:json.dump(value,f,default=str)
        f.write('}\n')
