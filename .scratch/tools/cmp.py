import json
a=json.load(open("base-out/lci/gaps.json")); b=json.load(open("out/dist/lci/gaps.json"))
print({k:(type(v).__name__, len(v) if hasattr(v,'__len__') else v) for k,v in b.items()})
def flat(o,p=""):
    if isinstance(o,dict):
        yield json.dumps(o,sort_keys=True)
    elif isinstance(o,list):
        for x in o: yield from flat(x)
for k in b:
    x=set(flat(a.get(k,[]) if isinstance(a.get(k),list) else [a.get(k)])); y=set(flat(b[k] if isinstance(b[k],list) else [b[k]]))
    if len(y)>1:
        for t,s in (("-",x-y),("+",y-x)):
            for l in sorted(s)[:12]: print(k,t,l[:700])
for n,p in (("base","base-out"),("new","out/dist")):
    m=json.load(open(f"{p}/lci/cheme-as-code-atlas-t-multifunctional.json"))
    dump=m.get("activities") or m.get("processes") or m.get("nodes") or m
    print(n, type(m).__name__, list(m)[:8] if isinstance(m,dict) else len(m))
