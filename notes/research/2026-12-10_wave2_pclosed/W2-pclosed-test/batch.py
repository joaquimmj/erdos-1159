import json,sys
from analyze import *
q=int(sys.argv[1]); tag=sys.argv[2]; out=sys.argv[3]; files=sys.argv[4:]
F=Field(q); pts,idx,lines=pg(F)
seen=set()
with open(out,'a') as fo:
    for fn in files:
        sets=json.load(open(fn)) if fn.endswith('.json') else [read_set(fn,F,idx)]
        for S in sets:
            S=sorted(S); key=tuple(S)
            if key in seen: continue
            seen.add(key)
            if len(S)>2*q: 
                continue
            r=analyze(F,S,pts,lines)
            if r.get('nontangent'): continue
            r['q']=q; r['tag']=tag; r['src']=fn.split('/')[-1]; r['S']=S
            fo.write(json.dumps(r)+"\n"); fo.flush()
