import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import *
from collections import Counter
import flint
A=allsets()
out=Counter()
for p in A:
    P,L=inc(p)
    for S in A[p]:
        Ss=set(S); ld=loads(p,S); s=len(S); d=s-p-1
        D=sum(1 for x in ld if x in (2,3))
        done=0
        for li in range(len(L)):
            if ld[li]!=1: continue
            P0i=[j for j in L[li] if j in Ss][0]
            u=P[li]; Q=P[P0i]
            aff,inf=affine_coords(p,S,u,Q)
            ctx,R=redei(p,aff)
            G,H,rem=split(p,ctx,R)
            assert not rem
            f=G.factor()
            cA=cB=cU=0
            for g,e in f[1]:
                dg=int(g.degrees()[0]); e=int(e)
                if e%3==1: cA+=dg
                elif e%3==2: cB+=dg
                cU+=dg*(e//3)
            # D' = defect lines not through P0
            Dp=sum(1 for i in range(len(L)) if ld[i] in (2,3) and P0i not in L[i])
            cc=cA+cB
            lhs=cc*p; rhs=Dp+1.5*cA*(cA-1)+2*cA*cB
            out[(p,s,d,cA,cB,cU,lhs<=rhs)]+=1
            done+=1
            if done>=6: break
for k in sorted(out): print(k,out[k])
