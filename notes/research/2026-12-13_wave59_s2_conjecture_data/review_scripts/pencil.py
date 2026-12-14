import sys; sys.path.insert(0,'.')
from indep import *
import itertools, statistics
F,S=load(sys.argv[1]); Ps=[int(x) for x in sys.argv[2].split(',')]
q=F.q; P=points(q); Ss=set(S)
ld={l:sum(1 for x in S if F.dot(l,x)==0) for l in P}
best={Pp:(10**9,None) for Pp in Ps}
for V in P:
    Ls=[l for l in P if F.dot(l,V)==0]
    # auxiliary line m not through V
    m=next(l for l in P if F.dot(l,V)!=0)
    X={l:F.norm(F.cross(l,m)) for l in Ls}
    inS=1 if V in Ss else 0
    for l1,l2 in itertools.combinations(Ls,2):
        u,w=X[l1],X[l2]; wu=F.cross(w,u); uw=F.cross(u,w)
        k=next(i for i in range(3) if wu[i])
        cls={}
        for l in Ls:
            if l in (l1,l2): continue
            x=X[l]; xu=F.cross(x,u); xw=F.cross(x,w)
            # beta = xu[k]/wu[k], alpha = xw[k]/uw[k]
            beta=F.M[xu[k]][F.I[wu[k]]]; alpha=F.M[xw[k]][F.I[uw[k]]]
            lam=F.M[beta][F.I[alpha]]
            cls.setdefault(F.lg[lam],[]).append(ld[l]-inS)
        assert len(cls)==q-1
        for Pp in Ps:
            groups={}
            for kk,v in cls.items(): groups.setdefault(kk%Pp,[]).extend(v)
            D=0
            for g in groups.values():
                md=sorted(g)[len(g)//2]; D+=sum(abs(a-md) for a in g)
            if D<best[Pp][0]: best[Pp]=(D,V)
print(sys.argv[1].split('/')[-1],"n",len(S),{Pp:(best[Pp][0],round(best[Pp][0]/len(S),4)) for Pp in Ps})
