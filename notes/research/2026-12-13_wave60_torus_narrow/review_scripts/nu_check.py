# Independent check of model nu vs exact generic-load law, H_{1,t}^{(e)}, t=2,3, prime p.
import numpy as np, itertools, sys, math
from math import comb
def prim_root(p):
    fac=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g
def run(p,t,e,curves,seed=0):
    # curves: list of (kappa, Bset) ; C_kappa={(a, kappa a^t)}, class [a]
    g=prim_root(p); dlog=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): dlog[x]=k; x=x*g%p
    cls=dlog%e
    A=np.arange(1,p,dtype=np.int64)
    load=np.zeros((p,p),dtype=np.int32)  # [alpha,beta]
    al=np.arange(1,p,dtype=np.int64)
    for kap,B in curves:
        Bm=np.isin(cls[A],list(B))
        for a in A[Bm]:
            y=kap*pow(int(a),t,p)%p
            beta=(y-al*a)%p
            load[al,beta]+=1
    L=load[1:,1:].ravel()   # alpha,beta !=0
    hist=np.bincount(L)
    P=hist/hist.sum()
    # model nu
    # per curve, given r: distribution of Y
    from itertools import permutations
    perms=list(permutations(range(t)))
    def curve_dist(kap,B,r):
        d=np.zeros(t+1)
        R=(r-dlog[kap])%e
        for s in perms:
            f=sum(1 for i in range(t) if s[i]==i)
            if f==t:
                # uniform on x1+..+xt=R
                cnt=np.zeros(t+1)
                for xs in itertools.product(range(e),repeat=t-1):
                    xt=(R-sum(xs))%e
                    y=sum(1 for v in xs+(xt,) if v in B)
                    cnt[y]+=1
                d+=cnt/cnt.sum()/len(perms)
            else:
                b=len(B)/e
                for y in range(f+1):
                    d[y]+=comb(f,y)*b**y*(1-b)**(f-y)/len(perms)
        return d
    nu=np.zeros(len(curves)*t+1)
    for r in range(e):
        tot=np.array([1.0])
        for kap,B in curves: tot=np.convolve(tot,curve_dist(kap,B,r))
        nu[:len(tot)]+=tot/e
    # uncoupled: independent r per curve
    unc=np.array([1.0])
    for kap,B in curves:
        dd=sum(curve_dist(kap,B,r) for r in range(e))/e
        unc=np.convolve(unc,dd)
    def fm(d,j): return sum(d[k]*math.perm(k,j) for k in range(len(d)))
    m=len(nu)
    Pp=np.zeros(max(m,len(P))); Pp[:len(P)]=P
    nup=np.zeros(len(Pp)); nup[:m]=nu
    tv=0.5*abs(Pp-nup).sum()
    print(f"p={p} t={t} e={e} curves={len(curves)} mu={sum(len(B)/e for _,B in curves):.2f} P0={P[0]:.4f} nu0={nu[0]:.4f} unc0={unc[0]:.4f} TV={tv:.4f}")
    print("  M_j exact:",[round(fm(P,j),3) for j in range(1,8)])
    print("  M_j nu   :",[round(fm(nu,j),3) for j in range(1,8)])
    print("  M_j unc  :",[round(fm(unc,j),3) for j in range(1,8)])
    return P,nu
if __name__=="__main__":
    # t=2, e=3, aligned: kappa in D_3 (class 0), B={0}: 9 curves mu=3
    p=1201; e=3; g=prim_root(p)
    kaps=[pow(g,3*i,p) for i in range(1,10)]
    run(p,2,e,[(k,{0}) for k in kaps])
    # t=2 e=4 aligned cosets B={0,2}
    p=1201; e=4; kaps=[pow(g,4*i,p) for i in range(1,7)]
    run(p,2,e,[(k,{0,2}) for k in kaps])
    # t=3 e=3, B={0}, aligned
    p=1201; e=3; kaps=[pow(g,3*i,p) for i in range(1,10)]
    run(p,3,e,[(k,{0}) for k in kaps])
    # t=3, e=2, B={0} aligned
    p=1201; e=2; kaps=[pow(g,2*i,p) for i in range(1,7)]
    run(p,3,e,[(k,{0}) for k in kaps])
