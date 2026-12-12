import numpy as np
from scipy.optimize import brentq, minimize_scalar
from kappa import rate, tconic, tcubic
from math import exp, factorial, log
def kap(p, r):
    p=np.array(p,float); a=-np.log(p[0]); xs=np.arange(len(p)); mu=p@xs; M=len(p)-1
    if -np.log(p[M])<=r*a: return M/a
    b=brentq(lambda b: rate(p,b)-r*a, mu+1e-9, M-1e-9); return b/a
for r in [1.0,1.5,2.0]:
    lam=0.005; pp=[exp(-lam)*lam**j/factorial(j) for j in range(12)]; pp[-1]+=1-sum(pp)
    bc=min((kap(tconic(t),r),t) for t in np.linspace(0.02,1,99))
    bq=min((kap(tcubic(t),r),t) for t in np.linspace(0.02,1,99))
    print(r,"poisson",round(kap(pp,r),4),"conic",bc,"cubic",bq)
