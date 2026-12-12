import sys, numpy as np, collections
import groups3 as GR
from pg import coords, index_of
from orbsat import orbits_of
from special import stab_orders
def lines_through(p,co,S):
    # compute E = sum over lines (x-1)^+ via pair enumeration: group pairs by connecting line
    from pg import norm
    Sl=[tuple(int(a) for a in co[P]) for P in S]
    cnt=collections.Counter()
    for i in range(len(Sl)):
        for j in range(i+1,len(Sl)):
            a,b=Sl[i],Sl[j]
            l=norm((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),p)
            cnt[l]+=1
    # line with x points has x(x-1)/2 pairs
    E=0; spec=collections.Counter()
    for l,c in cnt.items():
        x=int(round((1+(1+8*c)**0.5)/2)); E+=x-1; spec[x]+=1
    return E,dict(sorted(spec.items()))
name=sys.argv[1]; want=eval(sys.argv[2])  # list of (size,stab) multiset
for p in [int(x) for x in sys.argv[3:]]:
    G=getattr(GR,name)(p); co=coords(p); orbs,_=orbits_of(p,G,co); st,_=stab_orders(p,G,co,orbs)
    lab=[(len(O),st[i]) for i,O in enumerate(orbs)]
    # all choices of orbits matching 'want'
    import itertools
    cands=[[i for i in range(len(orbs)) if lab[i]==w] for w in want]
    for ch in itertools.product(*cands):
        if len(set(ch))<len(ch): continue
        S=[P for i in ch for P in orbs[i]]
        E,spec=lines_through(p,co,S)
        print(p,name,ch,'m',len(S),'E',E,'spec',spec,flush=True)
