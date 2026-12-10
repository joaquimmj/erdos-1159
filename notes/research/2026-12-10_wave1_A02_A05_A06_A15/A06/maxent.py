# Heuristic "first-moment / max-entropy" count of C-capped blocking sets of size s in a plane of order q.
# L(q,C,s) = ln binom(N,s) - N * D*,  D* = min KL(mu || hypergeom) over mu on {1..C} with
# E[X]=s(q+1)/N and E[X(X-1)]=s(s-1)/N (these two identities hold exactly for every s-set).
import numpy as np, math, sys
from scipy.optimize import minimize
from scipy.special import gammaln
def lbin(n,k): return gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
def Dstar(q,C,s):
    N=q*q+q+1; i=np.arange(1,C+1)
    lnu=np.array([lbin(q+1,j)+lbin(N-q-1,s-j)-lbin(N,s) for j in i])
    m1=s*(q+1)/N; m2=s*(s-1)/N
    f=np.vstack([i-m1,i*(i-1)-m2])
    # dual: D* = max_{a,b} -log sum nu_i exp(a f1+b f2)
    def g(x):
        z=lnu+x@f; M=z.max(); return M+math.log(np.exp(z-M).sum())
    best=None
    for x0 in ([0,0],[1,-0.3],[-1,0.3]):
        r=minimize(g,np.array(x0,float),method='BFGS',options={'gtol':1e-10,'maxiter':2000})
        if best is None or r.fun<best.fun: best=r
    val=-best.fun
    # infeasible moment problem -> dual unbounded (val huge)
    return val
def L(q,C,s):
    N=q*q+q+1; d=Dstar(q,C,s)
    return lbin(N,s)-N*d, d
if __name__=="__main__":
    qs=[int(a) for a in sys.argv[1:]] or [5,7,9,11,13,16,17,19,23,29,31,37,53,67,89,101,151,211,307,401,503,1009]
    for q in qs:
        out=[]
        for C in range(4,14):
            N=q*q+q+1; bestL=-1e18; bs=None
            for s in range(q, C*q+1):
                l,d=L(q,C,s)
                if d>50: continue
                if l>bestL: bestL,bs=l,s
            out.append((C,round(bestL,1),bs))
            if bestL>0: break
        print(q, out, flush=True)
