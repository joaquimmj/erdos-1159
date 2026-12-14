import sys; sys.path.insert(0,'.')
from ff import *
R='../../../../'
W=[("results/q7_cap4.txt",7),("results/q11_cap4.txt",11),("results/q13_cap5.txt",13),("results/q17_cap5.txt",17),("results/q19_cap5.txt",19),
("notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_23_cap5_s55_1.txt",23),
("notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_29_cap5_s78_1.txt",29),
("notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt",31)]
for path,p in W:
    G=PG(p,1)
    S=set()
    for line in open(R+path):
        line=line.strip()
        if not line or line[0]=='#': continue
        v=[int(x)%p for x in line.split()[:3]]
        f=next(x for x in v if x); iv=G.inv[f]; S.add(G.idx[tuple(G.mul[iv][x] for x in v)])
    load=[sum(1 for i in G.on[L] if i in S) for L in range(G.n)]
    bal=0
    for d in range(G.n):
        ls=G.thr[d]
        vals=[load[L] for L in ls]
        for k,l in enumerate(ls):
            rest=vals[:k]+vals[k+1:]
            if min(rest)==max(rest): bal+=1
    tang=max(sum(1 for L in G.thr[d] if load[L]==1) for d in S)
    print(p,len(S),min(load),max(load),'balanced flags',bal,'max tangents at a point of S',tang)
