import itertools, math
import numpy as np
def pois_mom(mu, coeffs):  # E_Pois F where F given as poly coeffs in falling-factorial basis? do direct sum
    pass
def EP(mu, f, N=80):
    k=np.arange(N); lp = -mu + k*np.log(mu) - np.array([math.lgamma(i+1) for i in k])
    w=np.exp(lp); return float((w*f(k)).sum())
def family(C,j0):
    fam=[]
    for d in range(1,j0+1):
        for R in itertools.combinations(range(1,C+1),d):
            for sg in (1,-1):
                vals=[sg*np.prod([x-r for r in R]) for x in range(1,C+1)]
                if min(vals)>=0: fam.append((sg,R))
    return fam
def rho(C,j0,grid=400):
    fam=family(C,j0); best=1e9; arg=None
    for mu in np.linspace(0.95,C+1,int((C+0.05)*grid)+1):
        m=-1e9
        for sg,R in fam:
            f=lambda k,sg=sg,R=R: sg*np.prod([k-r for r in R],axis=0)
            a=EP(mu,f); b=EP(mu,lambda k:f(k)**2)
            m=max(m,-a/math.sqrt(b))
        if m<best: best,arg=m,mu
    return best,arg,len(fam)
for C in range(4,8):
    r,a,n=rho(C,4)
    print(C,n,round(r,5),round(r*r,5),round(min(r*r,1/(C+2)**2),5),round(a,3))
# Z_r
def z(r,mu): return max(sum((-mu)**i/math.factorial(i) for i in range(J+1)) for J in range(1,r+1,2))
for K,r in [(2,7),(3,9),(4,13),(5,17),(6,19),(5,15),(6,17)]:
    Z=min(z(r,mu) for mu in np.linspace(0,K,4001)); print('Z',r,K,round(Z,4),round(z(r,K),4), Z>=math.exp(-K)/2)
