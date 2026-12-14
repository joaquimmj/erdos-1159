import sys,pickle; sys.path.insert(0,'.')
exec(open('q27.py').read().split('# two-graph set')[0])
from collections import Counter
for (s,t) in [(1,5),(2,5)]:
    S=pickle.load(open('S_%d_%d.pkl'%(s,t),'rb'))
    pts=[P[i] for i in S]
    tor=[p for p in pts if p[2]==1 and p[0] and p[1]]
    side=[p for p in pts if not (p[2]==1 and p[0] and p[1])]
    # curve constants c = y^s / x^t
    cs=Counter()
    for (x,y,z) in tor:
        c=pw[(lg[y]*s - lg[x]*t)%(q-1)]; cs[c]+=1
    print((s,t),'torus pts',len(tor),'side pts',side,'curves',dict(cs))
    # generic-line load moments: lines a x + b y + c z with a,b,c all nonzero
    gl=[L for L in inc if True]
    loads=[]
    for Li,L in enumerate(lines):
        if all(L): loads.append(sum(1 for i in inc[Li] if i in S))
    h=Counter(loads); N=len(loads)
    def fm(j):
        tot=0
        for v,c in h.items():
            r=1
            for i in range(j): r*=(v-i)
            tot+=r*c
        return tot/N
    print(' generic hist',sorted(h.items()),'moments',[round(fm(j),3) for j in range(1,6)])
