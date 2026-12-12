import sys; sys.path.insert(0,'..')
import groups3 as G
from v import load
from stab import norm
D='scratch/atk/W3-sporadic/coords/'
for f,gf in [('klein_p43_C5.txt',G.klein),('hesse_p37_C5.txt',G.hesse),('octa_p31_C5.txt',G.octa),('octa_p23_C5.txt',G.octa),('hesse_sub_p19_C5.txt',G.hesse36),('icosa_p29_C6.txt',G.icosa),('icosa_p41_C6.txt',G.icosa),('icosa31_p19.txt',G.icosa)]:
    p,pts,_=load(D+f); S=set(norm(x,p) for x in pts.tolist()); grp=gf(p)
    ok=all(norm([int(sum(int(g[i][k])*x[k] for k in range(3))) for i in range(3)],p) in S for g in grp for x in S)
    # orbits
    rem=set(S); orbs=[]
    while rem:
        x=rem.pop(); o={norm([int(sum(int(g[i][k])*x[k] for k in range(3))) for i in range(3)],p) for g in grp}; rem-=o; orbs.append(len(o))
    print(f,len(grp),'invariant',ok,'orbits',sorted(orbs))
