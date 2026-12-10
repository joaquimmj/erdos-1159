import sys, numpy as np
from maxent import L
from scipy.optimize import minimize_scalar
for q in [int(a) for a in sys.argv[1:]]:
    res=[]
    for C in range(4,40):
        grid=np.linspace(q*1.0, C*q, 60)
        vals=[]
        for s in grid:
            l,d=L(q,C,int(s))
            vals.append(l if d<50 else -1e18)
        k=int(np.argmax(vals)); s0=int(grid[k])
        # refine
        best=max((L(q,C,s)[0],s) for s in range(max(q,s0-q//20-2), min(C*q,s0+q//20+2)+1))
        res.append((C,round(best[0],1),best[1]))
        if best[0]>0: break
    print(q,res[-2:],flush=True)
