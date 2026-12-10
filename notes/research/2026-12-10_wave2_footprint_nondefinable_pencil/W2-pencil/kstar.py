import numpy as np
from kappa import kappa
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def mk(u,d):
    # u -> p_2..p_d >=0 via squares, scaled
    xs=np.arange(d+1)
    pj=u**2
    f2=sum(j*(j-1)*pj[j-2] for j in range(2,d+1)); mu=np.sqrt(f2)
    p1=mu-sum(j*pj[j-2] for j in range(2,d+1))
    p0=1-p1-pj.sum()
    if p1<0 or p0<=1e-9: return None
    return np.concatenate([[p0,p1],pj])
for d in range(2,8):
    def obj(u):
        p=mk(u,d)
        if p is None: return 50
        try: return kappa(p)
        except Exception: return 50
    bv=(99,None)
    for trial in range(25):
        u0=rng.uniform(0,0.6,size=d-1)
        if mk(u0,d) is None: continue
        r=minimize(obj,u0,method='Nelder-Mead',options={'maxiter':3000,'xatol':1e-8,'fatol':1e-10})
        if r.fun<bv[0]: bv=(r.fun,r.x)
    p=mk(bv[1],d); xs=np.arange(d+1)
    print(d, round(bv[0],5), np.round(p,4), "mu",round(p@xs,4), flush=True)
