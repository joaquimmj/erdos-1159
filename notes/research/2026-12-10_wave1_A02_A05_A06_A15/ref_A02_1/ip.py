import random, itertools; from pg import *
p=13; S=[norm(x,p) for x in load('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt')]
Sset=set(S); Ls=lines(p); P=points(p)
cnt={L:len(M&Sset) for L,M in Ls.items()}
print(len(S),min(cnt.values()),max(cnt.values()))
mons=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
def ev(x): return [pow(x[0],a,p)*pow(x[1],b,p)*pow(x[2],c,p)%p for a,b,c in mons]
def kernel(rows):
    m=[r[:] for r in rows]; ncol=len(m[0]); piv=[]; r=0
    for c in range(ncol):
        pr=next((i for i in range(r,len(m)) if m[i][c]),None)
        if pr is None: continue
        m[r],m[pr]=m[pr],m[r]; inv=pow(m[r][c],p-2,p); m[r]=[v*inv%p for v in m[r]]
        for i in range(len(m)):
            if i!=r and m[i][c]:
                f=m[i][c]; m[i]=[(a-f*b)%p for a,b in zip(m[i],m[r])]
        piv.append(c); r+=1
    free=[c for c in range(ncol) if c not in piv]
    ks=[]
    for f in free:
        v=[0]*ncol; v[f]=1
        for i,c in enumerate(piv): v[c]=(-m[i][f])%p
        ks.append(v)
    return ks
E={x:ev(x) for x in P}
random.seed(1); found={}
for _ in range(20000):
    sub=random.sample(S,9); k=kernel([E[x] for x in sub])
    if len(k)!=1: continue
    v=tuple(k[0]); on=[x for x in S if sum(a*b for a,b in zip(E[x],v))%p==0]
    if len(on)>=17: found[norm(v,p)]=on
for v,on in found.items():
    allpts=[x for x in P if sum(a*b for a,b in zip(E[x],v))%p==0]
    print('cubic',dict(zip(mons,v)),'S on',len(on),'all rational pts',len(allpts))
import pickle; pickle.dump(found,open('cub.pkl','wb'))
