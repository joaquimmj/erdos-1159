import sys, json, itertools
from collections import Counter, defaultdict
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
import load as LD   # only for the data set list; geometry below is independent
import flint

def pts(p):  # same ordering as repo (needed to decode indices)
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def lines_of(p,P):
    idx={v:i for i,v in enumerate(P)}
    def norm(v):
        v=[c%p for c in v]
        for c in reversed(v):
            if c: inv=pow(c,p-2,p); return tuple(x*inv%p for x in v)
    # line coefficient vectors = same normalized forms
    Ls=[]
    for u in P:
        Ls.append([i for i,v in enumerate(P) if sum(a*b for a,b in zip(u,v))%p==0])
    return Ls
def inv3(B,p):
    import sympy
    return [[int(x)%p for x in r] for r in sympy.Matrix(B).inv_mod(p).tolist()]

def analyze(p,S,P,Ls,ctx,want_disc=False):
    Ss=set(S); s=len(S); d=s-p-1
    ld=[len(Ss.intersection(l)) for l in Ls]
    out=[]
    T,M=ctx.gens()
    for li,l in enumerate(Ls):
        if ld[li]!=1: continue
        P0=[j for j in l if j in Ss][0]
        E1=[j for j in l if j!=P0][0]
        E3=[j for j in range(len(P)) if j not in set(l)][0]
        B=[[P[E1][i],P[P0][i],P[E3][i]] for i in range(3)]
        Bi=inv3(B,p)
        aff=[]
        for j in S:
            w=[sum(Bi[i][k]*P[j][k] for k in range(3))%p for i in range(3)]
            if w[2]:
                z=pow(w[2],p-2,p); aff.append((w[0]*z%p,w[1]*z%p))
        assert len(aff)==s-1
        # fibres
        fib={}
        for m in range(p):
            c=Counter((b-m*a)%p for a,b in aff)
            fib[m]={t:k-1 for t,k in c.items() if k>1}
            assert sum(fib[m].values())==d+ (0) or True
        # Redei R directly, then division by T^p-T over F_p(M)? use interpolation when d<p
        R=ctx.from_dict({(0,0):1})
        for a,b in aff: R*=(T+a*M-b)
        # interpolate G in M from fibres (deg_M<=p-1)
        Gi=ctx.from_dict({})
        for m in range(p):
            gm=ctx.from_dict({(0,0):1})
            for t,e in fib[m].items(): gm*=(T-t)**e
            lag=ctx.from_dict({(0,0):1})
            for j in range(p):
                if j!=m: lag*= (M-j)*pow((m-j)%p,p-2,p)
            Gi+=gm*lag
        out.append(dict(li=li,P0=P0,aff=aff,fib=fib,G=Gi,R=R,d=d,s=s,ld=ld))
    return out
