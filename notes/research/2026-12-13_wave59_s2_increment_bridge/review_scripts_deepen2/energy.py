import numpy as np, random, sys
from math import gcd
from gf import *
from propT import powfast
def setup(r):
    q,add,mul=make_field(3,r)
    inv=np.zeros(q,dtype=np.int64)
    for a in range(1,q): inv[a]=int(np.where(mul[a]==1)[0][0])
    P=plane(q); idx={tuple(x):i for i,x in enumerate(P.tolist())}
    return q,add,mul,inv,P,idx
def norm(v,inv,mul):
    for i in (2,1,0):
        if v[i]: 
            c=inv[v[i]]; return (int(mul[c,v[0]]),int(mul[c,v[1]]),int(mul[c,v[2]])) if i==2 else ((int(mul[c,v[0]]),1,0) if i==1 else (1,0,0))
def apply(M,pt,add,mul,inv):
    v=[add[add[mul[M[i][0],pt[0]],mul[M[i][1],pt[1]]],mul[M[i][2],pt[2]]] for i in range(3)]
    return norm(v,inv,mul)
def EH(Sset,q,mul,inv,s,t,e,gen):
    # H = {diag(a^s,a^t,1): a in <gen^e>}
    lam=1; tot=0; n=(q-1)//e; ge=1
    for _ in range(e): ge=mul[ge,gen]
    a=1
    for _ in range(n):
        As=1;At=1
        for _ in range(s): As=mul[As,a]
        for _ in range(t): At=mul[At,a]
        img=set()
        for (x,y,z) in Sset:
            img.add(norm([mul[As,x],mul[At,y],z],inv,mul))
        tot+=len(img & Sset)
        a=mul[a,ge]
    return tot/(n*len(Sset))
if __name__=="__main__":
    r=int(sys.argv[1]); q,add,mul,inv,P,idx=setup(r)
    gen=next(g for g in range(2,q) if len({1}|{int(x) for x in [1]})>0 and all(True for _ in [0]) and len(set(np.cumprod([1])))>0 and (lambda g: len({ (lambda k: k)(0)}) )(g) and  (lambda g:(lambda s:(s))(1))(g))
    # find generator properly
    for g in range(2,q):
        a=1; o=0
        while True:
            a=mul[a,g]; o+=1
            if a==1: break
        if o==q-1: gen=g; break
    sq=set(int(x) for x in powfast(q,mul,2)[1:])
    nons=[h for h in range(1,q) if h not in sq][0]
    x3=powfast(q,mul,3)
    S={(x,int(x3[x]),1) for x in range(1,q)}|{(x,int(mul[nons,x3[x]]),1) for x in range(1,q)}|{(1,0,0),(0,1,0)}
    S=set(S); assert len(S)==2*q
    out=[]
    divs=[e for e in range(1,q) if (q-1)%e==0 and e<q-1]
    cases=[(s,t) for t in range(2,int(sys.argv[2])+1) for s in range(1,t) if gcd(s,t)==1]
    for (s,t) in cases:
        for e in divs[:int(sys.argv[3])]:
            E=EH(S,q,mul,inv,s,t,e,gen); n=(q-1)//e
            bnd=2*gcd(abs(t-3*s),n)/n+1/q if t!=3*s else 1
            out.append((s,t,e,E,bnd)); print(f"diag s={s} t={t} e={e} |H|={n} E={E:.4f} bound={bnd:.4f} {'VIOL' if E>bnd+1e-9 else ''}",flush=True)
    # random conjugates: E_{AHA^-1}(S)=E_H(A^-1 S)
    rng=random.Random(1)
    for trial in range(int(sys.argv[4])):
        while True:
            M=[[rng.randrange(q) for _ in range(3)] for _ in range(3)]
            imgs={apply(M,pt,add,mul,inv) for pt in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]}
            if len(imgs)==4 and len({apply(M,pt,add,mul,inv) for pt in list(S)[:50]})==50: break
        T={apply(M,pt,add,mul,inv) for pt in S}
        if len(T)!=len(S): continue
        s,t,e=rng.choice([(1,4,1),(1,5,1),(2,5,1),(1,7,1),(3,4,2),(1,3,1)])
        if (q-1)%e: e=1
        E=EH(T,q,mul,inv,s,t,e,gen); print(f"conj s={s} t={t} e={e} E={E:.4f}",flush=True)
