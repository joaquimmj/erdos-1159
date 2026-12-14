# Independent GF(p^h) + PG(2,q) load counter (reviewer). No repo imports.
import itertools, numpy as np, collections, sys
def polymulmod(a,b,mod,p):
    h=len(mod)-1; res=[0]*(2*h)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): res[i+j]=(res[i+j]+x*y)%p
    for d in range(len(res)-1,h-1,-1):
        c=res[d]
        if c:
            for k in range(h+1): res[d-h+k]=(res[d-h+k]-c*mod[k])%p
    return res[:h]
def first_primitive(p,h):
    q=p**h
    for co in itertools.product(range(p),repeat=h):
        mod=list(co)+[1]
        if mod[0]==0: continue
        if h==1: return mod
        x=[0,1]+[0]*(h-2); cur=[1]+[0]*(h-1)
        for e in range(1,q):
            cur=polymulmod(cur,x,mod,p)
            if cur==[1]+[0]*(h-1): break
        if e==q-1: return mod
class Field:
    def __init__(s,p,h,mod=None):
        s.p,s.h,s.q=p,h,p**h
        s.mod=mod or first_primitive(p,h)
        q=s.q
        enc=lambda v: sum(c*p**k for k,c in enumerate(v))
        dec=lambda n:[(n//p**k)%p for k in range(h)]
        s.add=np.array([[enc([(a+b)%p for a,b in zip(dec(i),dec(j))]) for j in range(q)] for i in range(q)])
        s.neg=np.array([enc([(-a)%p for a in dec(i)]) for i in range(q)])
        # mul via log tables with generator x (primitive)
        s.exp=[0]*(q-1); cur=[1]+[0]*(h-1); x=[0,1]+[0]*(h-2) if h>1 else None
        if h==1:
            g=next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1) if p>2 else 1
            s.exp=[pow(g,k,p) for k in range(p-1)]
        else:
            for k in range(q-1):
                s.exp[k]=enc(cur); cur=polymulmod(cur,x,s.mod,p)
        assert len(set(s.exp))==q-1
        s.log={v:k for k,v in enumerate(s.exp)}
        M=np.zeros((q,q),dtype=np.int64)
        for a in range(1,q):
            for b in range(1,q): M[a,b]=s.exp[(s.log[a]+s.log[b])%(q-1)]
        s.mul=M
    def pw(s,a,e):
        if a==0: return 0 if e>0 else 1
        return s.exp[(s.log[a]*e)%(s.q-1)]
def loads(F,S):
    """S: list of ('a',x,y) affine, ('i',m) point (1:m:0), ('v',) point (0:1:0). returns Counter of loads over all q^2+q+1 lines"""
    q=F.q; aff=np.zeros((q,q),dtype=np.int64); vert=np.zeros(q,dtype=np.int64); inf=0
    pts=set(S); assert len(pts)==len(S),"dup"
    infm=[0]*q; hasv=0
    ms=np.arange(q)
    for P in pts:
        if P[0]=='a':
            _,x,y=P
            b=F.add[y, F.neg[F.mul[ms,x]]]   # b = y - m x
            aff[ms,b]+=1; vert[x]+=1
        elif P[0]=='i':
            aff[P[1],:]+=1; inf+=1
        else:
            vert+=1; inf+=1
    c=collections.Counter(aff.ravel().tolist()); c.update(vert.tolist()); c[inf]+=1
    assert sum(c.values())==q*q+q+1
    return dict(sorted(c.items()))
def summary(name,F,S,C=None):
    h=loads(F,S); mn,mx=min(h),max(h)
    print(f"{name}: q={F.q} |S|={len(S)} hist={h} blocking={mn>=1} cap={mx}"+(f" {'OK' if mn>=1 and mx<=C else 'FAIL'}" if C else ""),flush=True)
    return h
