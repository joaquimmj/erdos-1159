"""How much would the degree budget e(e-1) of Lemma Delta have to drop to kill a case? (exploration only)"""
import sys, lp_o as L
p=L.p; orig=L.beta
cases=[(int(a),int(b)) for a,b in (x.split('-') for x in sys.argv[2].split(','))]
for frac in [1.0,0.9,0.8,0.7,0.6,0.5,0.4]:
    L.beta=lambda s,t,w,frac=frac: orig(s,t,w)+ (s-w-p)*(s-w-p-1)*(1-frac)
    res=[]
    for k,s in cases:
        alive=[t[3] for t in L.tv(s) if 4*t[3]<=k*s and L.feasible(s,t,k,False) and L.feasible(s,t,k,True)]
        res.append(f'{k}-{s}:{alive}')
    print(frac,' '.join(res),flush=True)
