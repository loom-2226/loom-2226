"""Ordered exact digests of transaction/event records, without a full projection."""
import hashlib,json

def digests(kernel,convert):
    collections={"transactions":kernel.state.transactions}
    for label,obj in (("kernel",kernel),("state",kernel.state)):
        for key,value in vars(obj).items():
            if ("event" in key.lower() or "audit" in key.lower()) and isinstance(value,(list,tuple)):
                collections[label+"."+key]=value
    output={}
    for name,items in collections.items():
        h=hashlib.sha256()
        for item in items:
            h.update(json.dumps(convert(item),sort_keys=True,separators=(",",":"),ensure_ascii=True).encode())
            h.update(b"\n")
        output[name]={"count":len(items),"sha256":h.hexdigest()}
    return output
