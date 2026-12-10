import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import allsets
from chk import *
import flint
A=allsets(); p=5
P=points(p); L=lines_of(p,P); shown=0
for S in A[p]:
    Ss=set(S); ld=[len(Ss.intersection(l)) for l in L]
    for li in [i for i in range(len(L)) if ld[i]==1]:
        if len(S)-1-p>=p: continue
        P0=[j for j in L[li] if j in Ss][0]
        aff=coords(p,P,S,P[li],P0)
        r=analyse(p,aff,full=True)
        if r['eps']==0 and r['Dinf']==0 and r['Edeg']>0 and shown<3:
            shown+=1
            print(S,li,r)
            # independent: E via flint
            cnt=Counter()
            G=None
