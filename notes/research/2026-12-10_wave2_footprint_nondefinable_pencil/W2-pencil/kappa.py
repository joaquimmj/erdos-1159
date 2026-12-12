import numpy as np
from scipy.optimize import brentq, minimize_scalar
def rate(p, beta):
    # Cramer rate I(beta)=sup_t t*beta - log E e^{tX}, upper branch (beta>mean)
    xs=np.arange(len(p))
    f=lambda t: -(t*beta-np.log(np.dot(p,np.exp(t*xs))))
    r=minimize_scalar(f,bounds=(0,60),method='bounded')
    return -r.fun
def kappa(p):
    p=np.array(p,float); a=-np.log(p[0]); xs=np.arange(len(p)); mu=np.dot(p,xs); M=len(p)-1
    # find beta in (mu, M) with I(beta)=a ; I(M) = -log p[M]
    if -np.log(p[M])<=a: return M/a
    b=brentq(lambda b: rate(p,b)-a, mu+1e-9, M-1e-9)
    return b/a
# Poisson check
lam=0.01; from math import exp,factorial
p=[exp(-lam)*lam**j/factorial(j) for j in range(12)]; p[-1]+=1-sum(p)
print("poisson small", kappa(p))
def tconic(t): return [0.5+(1-t)**2/2, t*(1-t), t*t/2]
best=min(((kappa(tconic(t)),t) for t in np.linspace(0.02,1,99)))
print("thinned conic best",best)
for t in [0.1,0.3,0.5,0.7,1.0]: print(t,kappa(tconic(t)))
def tcubic(t):
    # elliptic-type cubic: line meets in 0 (1/3),1 (1/2),3 (1/6); thin with t
    from math import comb
    p=[0.0]*4
    for n,w in [(0,1/3),(1,1/2),(3,1/6)]:
        for j in range(n+1): p[j]+=w*comb(n,j)*t**j*(1-t)**(n-j)
    return p
best=min(((kappa(tcubic(t)),t) for t in np.linspace(0.02,1,99)))
print("thinned cubic best",best, "full cubic",kappa(tcubic(1.0)))
