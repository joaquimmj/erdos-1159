"""Icosahedral 31-axis configuration reduced mod p (p = +-1 mod 5, so sqrt5 in F_p).
Points: 6 five-fold, 10 three-fold, 15 two-fold axes of the icosahedron; lines = polars wrt x^2+y^2+z^2."""
import sys, json, itertools, collections
import numpy as np
from pg import coords, incid, index_of
def sqrt_mod(a,p):
    for x in range(p):
        if x*x%p==a%p: return x
    return None
def axes(p):
    r5=sqrt_mod(5,p); assert r5 is not None
    i2=pow(2,p-2,p); phi=(1+r5)*i2%p; iphi=pow(phi,p-2,p)
    def cyc(v): return [v,(v[1],v[2],v[0]),(v[2],v[0],v[1])]
    five=[]; three=[]; two=[]
    for s in (1,-1): five+=cyc((0,1,s*phi))
    for a,b in itertools.product((1,-1),(1,-1)): three.append((1,a,b))
    for s in (1,-1): three+=cyc((0,s*phi,iphi))
    two+=cyc((1,0,0))
    for a,b in itertools.product((1,-1),(1,-1)): two+=cyc((phi,a,b*iphi))
    f=lambda L:sorted(set(index_of(v,p) for v in L))
    return f(five),f(three),f(two)
if __name__=='__main__':
    for p in [int(x) for x in sys.argv[1:]]:
        F,T,W=axes(p); S=sorted(set(F+T+W))
        _,M=incid(p); x=np.zeros(M.shape[0],bool); x[S]=True; L=M[x].sum(0)
        print(p,'sizes',len(F),len(T),len(W),'total',len(S),'blocking',L.min()>=1,'cap',L.max(),'spectrum',dict(sorted(collections.Counter(L.tolist()).items())))
        json.dump({'p':p,'points':S},open(f'sets/icosa31_p{p}.json','w'))
