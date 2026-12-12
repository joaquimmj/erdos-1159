import sys; sys.path.insert(0,'scratch/atk/W9-construct')
import singer as sg
from collections import Counter
def pts(fn,p):
    S=set()
    for l in open(fn):
        if l.startswith('#') or not l.strip(): continue
        v=[int(a)%p for a in l.split()]
        for i in range(3):
            if v[i]: inv=pow(v[i],p-2,p); S.add(tuple(x*inv%p for x in v)); break
    return S
for p,fn,m in [(37,'p37_K5_singer_7_1.txt',201),(53,'p53_K6_singer_7_1.txt',409),(61,'p61_K6_singer_13_1.txt',291)]:
    S=pts('scratch/atk/W9-construct/wit/'+fn,p); N=p*p+p+1
    # enumerate all irreducible monic cubics until one makes S invariant
    import itertools
    found=False
    for f0,f1,f2 in itertools.product(range(1,p),range(p),range(p)):
        f=[f0,f1,f2]
        if any((x**3+f2*x*x+f1*x+f0)%p==0 for x in range(p)): continue
        cur=[1,0,0]; w=[0,1,0]; idx={}
        for i in range(N):
            v=cur
            for k in (2,1,0):
                pass
            # normalize
            for k in range(3):
                if v[k]: inv=pow(v[k],p-2,p); key=tuple(x*inv%p for x in v); break
            if key in idx: break
            idx[key]=i
            cur=sg.mulmod(cur,w,f,p)
        if len(idx)!=N: continue
        I=sorted(idx[s] for s in S)
        cs=Counter(i%m for i in I)
        if len(cs)*(N//m)==len(S) and all(c==N//m for c in cs.values()):
            # compute mu and loads
            Dset=[i for k,i in idx.items() if k[2]==0]
            mu=[0]*m
            for d in Dset: mu[d%m]+=1
            T=sorted(cs)
            loads=[sum(mu[(t-j)%m] for t in T) for j in range(m)]
            print(p,m,'f',f,'T',T,'loads min/max',min(loads),max(loads)); found=True; break
    print(p,'found',found,flush=True)
