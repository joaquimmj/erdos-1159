"""Upper bound on the power of an outside-point restriction: forbid outside types with v1 <= V entirely."""
import sys, lp_o as L
p=L.p; orig=L.otypes
cases=[(int(a),int(b)) for a,b in (x.split('-') for x in sys.argv[2].split(','))]
for V in [0,4,5,6,7,8]:
    L.otypes=lambda s,V=V: [v for v in orig(s) if v[0]>V]
    res=[]
    for k,s in cases:
        alive=[t[3] for t in L.tv(s) if 4*t[3]<=k*s and L.feasible(s,t,k,False) and L.feasible(s,t,k,True)]
        res.append(f'{k}-{s}:{alive}')
    print('forbid outside v1<=',V,' '.join(res),flush=True)
