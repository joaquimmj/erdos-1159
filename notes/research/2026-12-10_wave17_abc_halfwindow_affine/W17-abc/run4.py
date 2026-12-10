from a3 import *
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import allsets
A=allsets()
for p in A:
    Dst=Counter(); n=0
    for S in A[p]:
        for d,rk,nd,D in analyse(p,S,3,ntang=1,triples=False):
            for x in D:
                n+=1
                if x is None: Dst['exactcube']+=1
                else: Dst[('LBslack',x[0]-x[1],'UBgap',x[2]-x[0])]+=1
    print(p,n,sorted(Dst.items(),key=str))
