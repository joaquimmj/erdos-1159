"""Rigorous linear form of Lemma Delta_k (exploration of LP power):
   per w-secant l:  sum_m (EX_m-k)_+ + (C_k/|M|) #{m: EX_m=k} <= e(e-1),  C_k = e(e-1)-(e-k)(e-k-1);
   aggregated over w-secants as a row on outside columns weighted by v_w."""
import sys, lp_o as L
from fractions import Fraction as F
p=L.p; orig=L.system
KS=[int(x) for x in sys.argv[3].split(',')]
def EXw(v,w): return v[2]+2*v[3]-max(w-2,0)
def system(s,t,k,new):
    cols,Meq,req,ineq=orig(s,t,k,new)
    if new:
        for w in (1,2,3,4):
            if not L.delta_ok(s,w) or t[w-1]==0: continue
            e=s-w-p; Mn=p+1-w
            for kk in KS:
                if kk>=e: continue
                C=e*(e-1)-(e-kk)*(e-kk-1)
                row=[0 if b else -v[w-1]*(max(EXw(v,w)-kk,0)+F(C,Mn)*(EXw(v,w)==kk)) for b,v in cols]
                ineq.append(([float(x) for x in row],-t[w-1]*e*(e-1),f'L{w}_{kk}'))
    return cols,Meq,req,ineq
L.system=system
cases=[(int(a),int(b)) for a,b in (x.split('-') for x in sys.argv[2].split(','))]
for k,s in cases:
    alive=[t[3] for t in L.tv(s) if 4*t[3]<=k*s and L.feasible(s,t,k,False) and L.feasible(s,t,k,True)]
    print(f'{k}-{s}:{alive}',flush=True)
