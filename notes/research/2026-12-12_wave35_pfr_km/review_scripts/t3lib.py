from indep import *
rng=np.random.default_rng(7)
def affine_min(p,S):
    P=pts_prime(p)[S]; L=lines_prime(p); ld=((L@P.T)%p==0).sum(1); l=L[np.argmin(ld)]
    return chart(p,P,tuple(l))
def bohr1(p,X,Y):
    N=len(X); best=0
    for a in range(p):
        for b in range(p):
            if a==0 and b==0: continue
            c=np.bincount((a*X+b*Y)%p,minlength=p).astype(float); v=c.var()
            if v==0: continue
            cs=np.concatenate([[0],np.cumsum(np.concatenate([c,c]))])
