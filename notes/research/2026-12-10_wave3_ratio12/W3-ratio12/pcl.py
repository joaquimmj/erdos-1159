from core import *
def add(A,B,p):
    R=dict(A)
    for k,c in B.items(): R[k]=(R.get(k,0)+c)%p
    return {k:v for k,v in R.items() if v}
def der(f,v1,v2,p): return add(bmul(v1,dT(f,p),p),bmul(v2,dm(f,p),p),p)
def pstatus(G,K,p):
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    w1={(1,0):1}; w2={(0,1):1}
    for _ in range(p): w1=der(w1,v1,v2,p); w2=der(w2,v1,v2,p)
    Dl=add(bmul(v1,w2,p),{k:(-c)%p for k,c in bmul(v2,w1,p).items()},p)
    if Dl: return 'no'
    if w1==v1 and w2==v2: return 'vp=v'
    return 'pclosed'
