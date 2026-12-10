import itertools
from fractions import Fraction
tr=[(a,b,c) for a in range(7) for b in range(a+1,7) for c in range(b+1,7)]
ti={t:i for i,t in enumerate(tr)}
perms=list(itertools.permutations(range(7)))
cache={}
def canon(m):
    if m in cache: return cache[m]
    T=[tr[i] for i in range(35) if m>>i&1]
    best=None
    for p in perms:
        mm=0
        for a,b,c in T:
            mm|=1<<ti[tuple(sorted((p[a],p[b],p[c])))]
        if best is None or mm<best: best=mm
    cache[m]=best; return best
Q=[3,4,5,7,8,9,11,13,16,17,19,23,25,27]
D={}
for q in Q:
    d={}
    for line in open('m%d.txt'%q):
        k,v=map(int,line.split()); c=canon(k); d[c]=d.get(c,0)+v
    D[q]=d
types=sorted(set().union(*[D[q].keys() for q in Q]))
print('types',len(types))
primes=[5,7,11,13,17,19,23]
def interp(xs,ys,x):
    s=Fraction(0)
    for i,(xi,yi) in enumerate(zip(xs,ys)):
        t=Fraction(yi)
        for j,xj in enumerate(xs):
            if j!=i: t*=Fraction(x-xj,xi-xj)
        s+=t
    return s
bad={}
for t in types:
    ys=[D[p].get(t,0) for p in primes]
    # check degree<=6 consistency: use first 7 (all), can't cross-validate; use 6 primes predict 7th too
    pred23=interp(primes[:6],ys[:6],23)
    for q in [3,4,8,9,16,25,27]:
        v=interp(primes,ys,q)
        if v!=D[q].get(t,0): bad.setdefault(t,[]).append((q,D[q].get(t,0),v))
    if pred23!=ys[6]: bad.setdefault(t,[]).append(('deg>5',))
nlines=lambda t: bin(t).count('1')
for t,b in bad.items(): print(nlines(t),[x for x in b])
print('nbad',len(bad))
