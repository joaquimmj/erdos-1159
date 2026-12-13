import numpy as np
from scipy.optimize import minimize
from math import factorial, log
def h0(mu, K):
    k = np.arange(K+1); lf = np.array([log(factorial(i)) for i in k])
    obj = lambda h: np.sum(h*(np.log(np.maximum(h,1e-300)) + lf))
    cons = [{'type':'eq','fun':lambda h: h.sum()-1},{'type':'eq','fun':lambda h: h@k-mu},{'type':'eq','fun':lambda h: h@(k*(k-1))-mu*mu}]
    h0 = np.ones(K+1)/(K+1)
    r = minimize(obj, h0, constraints=cons, bounds=[(1e-12,1)]*(K+1), method='SLSQP', options={'ftol':1e-14,'maxiter':1000})
    return r.x[0] if r.success else np.nan
for K in (4,6,9,12):
    best = min((h0(mu,K),mu) for mu in np.arange(1.0, K-1.3, 0.02))
    print(K, round(best[0],4), round(best[1],2))
