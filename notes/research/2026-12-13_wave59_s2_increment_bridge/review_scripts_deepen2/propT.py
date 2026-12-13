import numpy as np, sys
from math import gcd
from gf import *
def powtab(q,mul,e):
    out=np.zeros(q,dtype=np.int64)
    for x in range(q):
        y=1
        for _ in range(e% (q-1) if e%(q-1) else q-1): y=mul[y,x]
        out[x]=y if x else 0
    return out
def powfast(q,mul,e):
    # repeated squaring per element
    out=np.zeros(q,dtype=np.int64)
    for x in range(1,q):
        res=1; b=x; k=e
        while k:
            if k&1: res=mul[res,b]
            b=mul[b,b]; k>>=1
        out[x]=res
    return out
if __name__=='__main__':
    for r in [2,3,5]:
        q,add,mul=make_field(3,r)
        P=plane(q); lines=P  # self-dual coordinates
        sq=set(powfast(q,mul,2)[1:].tolist())
        for k in range(1,r):
            if gcd(k,r)!=1: continue
            s=3**k; xs=powfast(q,mul,s)
            good=[];hist=None
            for g in range(1,q):
                pts=[(x,xs[x],1) for x in range(1,q)]+[(x,mul[g,xs[x]],1) for x in range(1,q)]+[(1,0,0),(0,1,0)]
                pts=np.array(pts)
                if len(set(map(tuple,pts.tolist())))!=2*q: continue
                L=loads(pts,lines,add,mul)
                ok = L.min()>=1 and L.max()<=4
                if ok: good.append(g)
                if g==[h for h in range(1,q) if h not in sq][0]:
                    hist=dict(zip(*np.unique(L,return_counts=True)))
            nonsq=[h for h in range(1,q) if h not in sq]
            print(f"q={q} k={k} sigma={s}: #good g={len(good)}/{q-1}, good==nonsquares: {sorted(good)==sorted(nonsq)}; hist(first nonsq)={ {int(a):int(b) for a,b in hist.items()} }",flush=True)
