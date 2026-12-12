import json, itertools
from core import *
from pcl import add, der
p=7;P,Lines=build(p)
H=json.load(open('hesse7.json'))
for S in H[:5]:
    ld=loads(S,Lines)
    # 2-secant graph
    adj={x:set() for x in S}
    for li,L in enumerate(Lines):
        if ld[li]==2:
            a,b=[i for i in L if i in S]; adj[a].add(b); adj[b].add(a)
    comps=[];seen=set()
    for x in S:
        if x in seen: continue
        st=[x];c=set()
        while st:
            y=st.pop()
            if y in c: continue
            c.add(y); st+=list(adj[y])
        seen|=c; comps.append(sorted(c))
    # choose Q0 as in affine(): reproduce the coordinate map
    ld=loads(S,Lines)
    Q=[q for q in S if any(ld[li]==1 and q in L for li,L in enumerate(Lines))][0]
    aff=affine(S,p,P,Lines,Qi=Q)
    others=[x for x in S if x!=Q]
    lin={x:{(1,0):1,(0,1):aff[i][0]%p,(0,0):(-aff[i][1])%p} for i,x in enumerate(others)}
    lin[Q]={(0,0):1}   # line at infinity -> 1 in chart
    G,K=redei(aff,p); v1={k:(-c)%p for k,c in K.items()}; v2=G
    def prod(c):
        r={(0,0):1}
        for x in c: r=bmul(r,lin[x],p)
        return r
    C=[prod(c) for c in comps]
    ok=[]
    for i,j in itertools.combinations(range(len(C)),2):
        e=add(bmul(C[j],der(C[i],v1,v2,p),p),{k:(-c)%p for k,c in bmul(C[i],der(C[j],v1,v2,p),p).items()},p)
        ok.append(not e)
    print([len(c) for c in comps], 'first integrals C_i/C_j invariant:',ok)
