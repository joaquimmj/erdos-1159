import numpy as np, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../../..'))
WDIR = os.path.abspath(os.path.join(HERE, '..'))
from scipy.optimize import linprog
from indep_lp import spectrum, build
def cm(p,k,s,t4):
    t=spectrum(p,s,t4); cols,R,b=build(p,s,k,t); A=np.array(R,float).T
    kr=[-(1 if c[0] and c[1][3]==k else 0) for c in cols]
    cl=np.array([1.0 if (not c[0] and c[1][1]==0 and c[1][2]==0) else 0 for c in cols])
    lo=linprog(cl,A_ub=[kr],b_ub=[-1],A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    return round(lo.fun,3) if lo.status==0 else None
for p,k,s,ts in [(17,9,36,[79,80,81]),(17,10,36,[80,85,90]),(19,12,41,[108,115,123]),(17,9,30,None)]:
    if ts is None:
        import re; txt=open(os.path.join(REPO, 'results/counting/final_status_p17.txt')).read()
        ts=[int(x) for x in re.search(r'k=9 s=30: open, t4 in \[([\d, ]+)\]',txt).group(1).split(',')]
    print(p,k,s,[(t,cm(p,k,s,t)) for t in ts])
