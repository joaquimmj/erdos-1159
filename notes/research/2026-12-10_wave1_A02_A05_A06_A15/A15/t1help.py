import sys; sys.path.insert(0,'/tmp/claude-0/s/421344227245/scratchpad/atk/A15')
from fol import *
import sympy as sp, collections
u,v,w=sp.symbols('u v w')
def read(fn):
    S=[]
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        S.append(tuple(int(t) for t in line.split()[:3]))
    return S
def theta_of(S,p):
    n=len(S); d=n-p-1
    B,ms=log_derivations(S,p,d)
    m=len(ms)
    # pick basis vector not euler: compute omega for each, find one with nonzero omega
    for b in B:
        comps=[sum(int(b[k*m+i])*u**a*v**bb*w**c for i,(a,bb,c) in enumerate(ms)) for k in range(3)]
        A,Bq,C=comps
        om=[sp.Poly(v*C-w*Bq,u,v,w,modulus=p),sp.Poly(w*A-u*C,u,v,w,modulus=p),sp.Poly(u*Bq-v*A,u,v,w,modulus=p)]
        if any(not o.is_zero for o in om):
            return comps,om,d
