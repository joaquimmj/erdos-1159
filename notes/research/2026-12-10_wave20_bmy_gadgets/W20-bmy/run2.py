import json,sys,collections
from tool import *
p=int(sys.argv[1]); fn=sys.argv[2]
rows=[]
for S in json.load(open(fn)):
    ld,t=profile(p,S); n=len(S)
    ne,rA,rAb,ok=lift_test(p,S)
    D=t[2]+.75*t[3]-n-sum((k-4)*v for k,v in t.items() if k>4)
    rows.append((n,t[0],ld.max(),t[2],t[3],t[4],t[5],D,ne,rA,rAb-rA,ok))
    print(f"p={p} n={n} empty={t[0]} max={ld.max()} t2..t5={t[2]},{t[3]},{t[4]},{t[5]} D_H={D:+.2f} eqs={ne} rankA={rA}/{2*n-8} obstr={rAb-rA} coker={ne-rA} lift={'YES' if ok else 'no'}",flush=True)
lif=[r for r in rows if r[-1]]
print(f"SUMMARY p={p} file={fn}: {len(rows)} sets, liftable {len(lif)}, violators {sum(1 for r in rows if r[7]<0)}, liftable violators {sum(1 for r in lif if r[7]<0)}")
