import numpy as np, itertools, math, sys
def gf(r):
    q=3**r
    # elements as int base-3 digits; find primitive poly x^r + c_{r-1}x^{r-1}+...+c0
    digs=np.array([[ (v//3**i)%3 for i in range(r)] for v in range(q)])
    pw=3**np.arange(r)
    def tovec(v): return digs[v]
    for coeffs in itertools.product(range(3),repeat=r):
        if coeffs[0]==0: continue
        # multiply by x: shift
        exp=[1]; cur=np.zeros(r,int); cur[0]=1
        seen=set([1]); ok=True
        for k in range(1,q-1):
            top=cur[r-1]; cur=np.roll(cur,1); cur[0]=0
            cur=(cur - top*np.array(coeffs))%3
            v=int((cur*pw).sum())
            if v==1: ok=False;break
            exp.append(v)
        if ok and len(set(exp))==q-1: break
    exp=np.array(exp); log=np.zeros(q,int); log[exp]=np.arange(q-1)
    add=((digs[:,None,:]+digs[None,:,:])%3*pw).sum(-1)
    neg=(((3-digs)%3)*pw).sum(-1)
    return q,exp,log,add,neg
def run(r,t,kap_logs):
    q,exp,log,add,neg=gf(r)
    load=np.zeros((q,q),np.int32)
    al=np.arange(1,q)
    for kl in kap_logs:
        for lx in range(q-1):
            x=exp[lx]; y=exp[(kl+t*lx)%(q-1)]
            ax=exp[(log[al]+lx)%(q-1)]
            beta=add[y,neg[ax]]
            load[al,beta]+=1
    L=load[1:,1:].ravel(); L=L[:]
    # exclude beta=0 already (index 0); alpha=0 excluded
    h=np.bincount(L); P=h/h.sum()
    fm=[sum(P[k]*math.perm(k,j) for k in range(len(P))) for j in range(1,5)]
    print(f"q={q} t={t} P0={P[0]:.4f} hist={dict(enumerate(h))} M1..4={[round(v,3) for v in fm]}")
for r in map(int,sys.argv[1:]):
    q=3**r
    run(r,5,[0,(q-1)//2])   # kappa = 1, -1
