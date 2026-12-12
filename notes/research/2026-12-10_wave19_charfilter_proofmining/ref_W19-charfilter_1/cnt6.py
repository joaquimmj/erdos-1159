import struct,itertools,sys
from fractions import Fraction
def load(q):
    f=open('inc%d.bin'%q,'rb').read(); q_,N=struct.unpack('ii',f[:8]); fr=list(struct.unpack('4i',f[8:24]))
    lt=struct.unpack('%di'%(N*N),f[24:24+4*N*N]); on=f[24+4*N*N:]
    return N,fr,lt,on
tr=[t for t in itertools.combinations(range(6),3)]; ti={t:i for i,t in enumerate(tr)}
perms=list(itertools.permutations(range(6))); cache={}
def canon(m):
    if m in cache: return cache[m]
    T=[tr[i] for i in range(20) if m>>i&1]
    b=min(sum(1<<ti[tuple(sorted((p[a],p[c],p[d])))] for a,c,d in T) for p in perms); cache[m]=b; return b
D={}
for q in [2,3,4,5,7,8,9,11,13,16,17,19,23,25,27]:
    N,fr,lt,on=load(q); fs=set(fr); d={}
    for x in range(N):
        if x in fs: continue
        for y in range(x+1,N):
            if y in fs: continue
            pts=fr+[x,y]; m=0
            for i,(a,b,c) in enumerate(tr):
                A,B,C=pts[a],pts[b],pts[c]
                if on[lt[A*N+B]*N+C]: m|=1<<i
            k=canon(m); d[k]=d.get(k,0)+1
    D[q]=d
primes=[5,7,11,13,17]
def interp(xs,ys,x):
    s=Fraction(0)
    for i,(xi,yi) in enumerate(zip(xs,ys)):
        t=Fraction(yi)
        for j,xj in enumerate(xs):
            if j!=i: t*=Fraction(x-xj,xi-xj)
        s+=t
    return s
types=set().union(*D.values()); print('types',len(types))
for t in types:
    ys=[D[p].get(t,0) for p in primes]
    for q in [2,3,4,8,9,16,19,23,25,27]:
        if interp(primes,ys,q)!=D[q].get(t,0): print('MISMATCH',bin(t),q,D[q].get(t,0),interp(primes,ys,q))
print('done')
