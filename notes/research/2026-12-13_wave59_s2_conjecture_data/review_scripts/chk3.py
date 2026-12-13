from ind import *
from collections import Counter
def mi(c):
    n=sum(c.values()); a=Counter(); b=Counter()
    for (x,y),v in c.items(): a[x]+=v; b[y]+=v
    return sum(v/n*math.log(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def pmi(q,pts,lines,ptl,S):
    ind=np.zeros(len(pts),bool); ind[S]=True; ld=[int(ind[L].sum()) for L in lines]
    pin=Counter(); pout=Counter()
    for O in range(len(pts)):
        Ls=[ld[j] for j in ptl[O]]; t=pin if ind[O] else pout
        for i in range(len(Ls)):
            for j in range(len(Ls)):
                if i!=j: t[(Ls[i],Ls[j])]+=1
    return q*mi(pin),q*mi(pout)
rng=random.Random(11)
for name in ['cap_q11_C4','cap_q11_C5','cap_q9_C4']:
    q,S=loadset(name); F,pts,lines=plane(q)
    ptl=[[] for _ in pts]
    for j,L in enumerate(lines):
        for x in L: ptl[x].append(j)
    w=pmi(q,pts,lines,ptl,S)
    R=[pmi(q,pts,lines,ptl,rng.sample(range(len(pts)),len(S))) for _ in range(20)]
    a=np.array(R)
    print(name,'witness %.3f %.3f'%w,'random20 in: mean %.3f sd %.3f max %.3f | out: mean %.3f sd %.3f'%(a[:,0].mean(),a[:,0].std(),a[:,0].max(),a[:,1].mean(),a[:,1].std()))
