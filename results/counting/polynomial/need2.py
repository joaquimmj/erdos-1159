import sys, lp_o as L
p=L.p; orig=L.beta
cases=[(int(a),int(b)) for a,b in (x.split('-') for x in sys.argv[2].split(','))]
for W in (1,2,3,4):
  for d in [2,4,6,8,10,14]:
    L.beta=lambda s,t,w,d=d,W=W: orig(s,t,w)+ (d if w==W else 0)
    res=[]
    for k,s in cases:
        alive=[t[3] for t in L.tv(s) if 4*t[3]<=k*s and L.feasible(s,t,k,False) and L.feasible(s,t,k,True)]
        res.append(f'{k}-{s}:{alive}')
    print('w',W,'budget-',d,' '.join(res),flush=True)
