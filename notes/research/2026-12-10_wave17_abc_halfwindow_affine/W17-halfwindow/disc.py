import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import *
from collections import Counter
import flint, sympy
A=allsets()
res=Counter()
for p in A:
    P,L=inc(p)
    for S in A[p]:
        Ss=set(S); ld=loads(p,S); s=len(S); d=s-p-1
        if s>2*p+1: continue
        cnt=0
        for li in range(len(L)):
            if ld[li]!=1: continue
            P0i=[j for j in L[li] if j in Ss][0]
            aff,inf=affine_coords(p,S,P[li],P[P0i])
            ctx,R=redei(p,aff); G,H,rem=split(p,ctx,R)
            Ts,Ms=sympy.symbols('T M')
            g=sympy.Poly(sum(int(c)*Ts**k[0]*Ms**k[1] for k,c in G.to_dict().items()),Ts,Ms,modulus=p)
            D=sympy.Poly(sympy.discriminant(g.as_expr(),Ts),Ms,modulus=p)
            degD=D.degree()
            rat=sum(1 for m in range(p) for _ in [0] )
            # rational part: sum of orders at m in F_p
            ordsum=0
            Dc=D
            for m in range(p):
                while not Dc.is_zero and Dc.eval(m)%p==0:
                    Dc=Dc.quo(sympy.Poly(Ms-m,Ms,modulus=p)); ordsum+=1
            # t3',t4' not through P0
            t3=sum(1 for i in range(len(L)) if ld[i]==3 and P0i not in L[i])
            t4=sum(1 for i in range(len(L)) if ld[i]==4 and P0i not in L[i])
            res[(p,s,d,d*(d-1),degD,ordsum,t3+2*t4)]+=1
            cnt+=1
            if cnt>=3: break
for k in sorted(res): print(k,res[k])
