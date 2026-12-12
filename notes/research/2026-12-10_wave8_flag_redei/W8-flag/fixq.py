"""Flag model + exact pair identities, linear because x is fixed."""
import sys, json
from collections import defaultdict
from flag import Flag, tvec
def add_fixed_pairs(F, x):
    for a in F.Pin:
        F.eq({F.X[a]:1}, x.get(a,0), ('xfix',a))
    for ia,a in enumerate(F.Pin):
        for a2 in F.Pin[ia:]:
            row=defaultdict(int)
            for (i,M),wv in F.W.items():
                if i<2: continue
                c=M.count(a)*(M.count(a2)-(1 if a==a2 else 0))
                if c: row[wv]+=c
            F.eq(row, x.get(a,0)*x.get(a2,0)-(x.get(a,0) if a==a2 else 0), ('Q1',a,a2))
    for b in F.Pout:
        for a in F.Pin:
            row=defaultdict(int)
            for i in (1,2,3,4):
                for M,uv in F.Uib[i,b]:
                    if M.count(a): row[uv]+=M.count(a)
            row[F.Z[b]]-=x.get(a,0)
            F.eq(row,0,('Q2',b,a))
def run134(r, x_of_gamma, tl=60, obj=None):
    q=3*r+2; s=2*q-1; t3=3*q-5; t=tvec(q,s,t3); assert t[2]==0
    F=Flag(q,s,t)
    prof=lambda g:(2+g,0,3*r+1-3*g,2*g)
    x={prof(g):v for g,v in x_of_gamma.items()}
    assert all(a in F.Pin for a in x), (x, F.Pin)
    add_fixed_pairs(F,x)
    st,sol=F.solve(True,tl,objective=obj(F) if obj else None)
    return F,st,sol
if __name__=='__main__':
    for r in range(int(sys.argv[1]),int(sys.argv[2]),2):
        xg={r-1:6*r+3-(r-3), r-2:r-3}
        F,st,sol=run134(r,xg)
        print('r',r,'q',3*r+2,st,flush=True)
        if sol:
            print('  viol',F.check(sol)[:2])
            for k,v in sorted(sol.items(),key=str):
                if k[0] in 'zw': print('  ',k,v)
