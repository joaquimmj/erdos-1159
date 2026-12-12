import sys, itertools
p=int(sys.argv[1]); q=p; n=6
# find irreducible primitive poly deg 6 over F_p by brute force: represent elements as int base p
def mulpoly(a,b,mod):
    # a,b lists len n; mod monic list len n+1 (coeffs low->high)
    r=[0]*(2*n-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                r[i+j]=(r[i+j]+x*y)%p
    for d in range(2*n-2,n-1,-1):
        c=r[d]
        if c:
            for k in range(n+1):
                r[d-n+k]=(r[d-n+k]-c*mod[k])%p
    return tuple(r[:n])
import random
Q6=p**6; order=Q6-1
def factors(m):
    f=set();d=2
    while d*d<=m:
        while m%d==0: f.add(d); m//=d
        d+=1
    if m>1: f.add(m)
    return f
fs=factors(order)
random.seed(1)
while True:
    mod=[random.randrange(p) for _ in range(n)]+[1]
    if mod[0]==0: continue
    # build power table of x
    x=tuple([0,1]+[0]*(n-2))
    one=tuple([1]+[0]*(n-1))
    pw=[one]; cur=one; ok=True
    seen={one:0}
    for i in range(1,order):
        cur=mulpoly(cur,x,mod)
        if cur in seen: ok=False;break
        seen[cur]=i; pw.append(cur)
    if ok: break
log=seen
def add(a,b): return tuple((u+v)%p for u,v in zip(a,b))
def tr_to(a_idx, deg):  # trace F_{p^6}->F_{p^deg}: sum of a^{p^{deg*k}}
    s=tuple([0]*n)
    for k in range(6//deg):
        s=add(s,pw[(a_idx*pow(p,deg*k))%order])
    return s
NP=q**4+q**2+1; M=q*q+q+1
# lines of PG(2,q^2): {x : Tr_{q^6/q^2}(a x)=0}, a ranges over points
zero=tuple([0]*n)
# precompute trace F6->F2 for all elements (index)
T2=[tr_to(i,2) for i in range(order)]
T3=[tr_to(i,3) for i in range(order)]
# PG(2,q) points = K*/k*: K* = <h>, h=g^{q^3+1}; label j mod M; element h^j = g^{j(q^3+1)}
# lines of PG(2,q): {j : Tr_{K/k}(c h^j)=0}; Tr_{K/k} of element in K = Tr_{F6/F3}? no: Tr_{K/k}(y)= y+y^q+y^{q^2}
def trKk(idx):
    s=zero
    for k in range(3): s=add(s,pw[(idx*q**k)%order])
    return s
linesq=set()
for c in range(M):
    L=frozenset(j for j in range(M) if trKk((c+j)*(q**3+1))==zero)
    linesq.add(L)
linesq=list(linesq); assert len(linesq)==M
inv2=pow(2,-1,M)
bad=0; patterns=set()
for a in range(NP):
    cnt=[0]*M
    for i in range(NP):
        if T2[(a+i)%order]==zero: cnt[i%M]+=1
    tang=frozenset(j for j in range(M) if cnt[j]==1)
    ext=frozenset(j for j in range(M) if cnt[j]==0)
    sec=frozenset(j for j in range(M) if cnt[j]==2)
    assert max(cnt)<=2
    V=frozenset((j*inv2)%M for j in tang)
    if V not in linesq: bad+=1; continue
    Vl=sorted(V)
    E=frozenset((x+y)%M for x in Vl for y in Vl if x!=y)
    if E!=ext: bad+=1
    patterns.add((len(ext),len(tang),len(sec)))
print("q",q,"bad",bad,"patterns",patterns)
