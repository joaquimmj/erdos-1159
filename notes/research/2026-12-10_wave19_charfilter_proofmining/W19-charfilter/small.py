import sys, json, os
sys.path.insert(0,'.')
from gf import PG
from gen import find, minimalize
q=int(sys.argv[1]); lo=int(sys.argv[2]); hi=int(sys.argv[3]); runs=int(sys.argv[4]); tl=float(sys.argv[5])
G=PG(q); fn='sets_q%d.json'%q; out=set(map(tuple,json.load(open(fn)))) if os.path.exists(fn) else set()
for r in range(runs):
    S=find(G,lo,hi,1000+r,tl)
    print(r, None if S is None else len(S), flush=True)
    if S:
        for k in range(3):
            M=minimalize(G,S,k); out.add(tuple(M))
json.dump(sorted(out),open(fn,'w'))
