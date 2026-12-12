import sys, numpy as np, time
rng=np.random.default_rng(1)
def contrib(h,i):  # vector over s: h[(i-s)%n]
    n=len(h); return np.roll(h[::-1],i+1)  # h[(i-s)] : check below
def search(m,t,iters=20000,restarts=5):
    n=len(m); h=(m!=0).astype(np.int32)
    # build matrix rows lazily
    s_idx=np.arange(n)
    def vec(i): return h[(i-s_idx)%n]
    best=None
    for r in range(restarts):
        I=list(rng.choice(n,t,replace=False)); I[0]=0
        cnt=sum(vec(i) for i in I)
        unc=int((cnt==0).sum())
        T=1.0
        for it in range(iters):
            if unc==0: break
            k=rng.integers(1,t)
            # choose new element hitting a random uncovered s
            zs=np.nonzero(cnt==0)[0]; s=rng.choice(zs)
            cand=np.nonzero(h)[0]; j=(s+rng.choice(cand))%n  # j - s in H
            old=I[k]; c2=cnt-vec(old)+vec(j); u2=int((c2==0).sum())
            if u2<=unc or rng.random()<np.exp(-(u2-unc)/T):
                I[k]=j; cnt=c2; unc=u2
            T=max(0.05,T*0.9995)
        if unc==0:
            capv=(sum(m[(i-s_idx)%n].astype(int) for i in I)).max()
            return True,sorted(I),capv
        if best is None or unc<best: best=unc
    return False,best,None
if __name__=="__main__":
    for q in map(int,sys.argv[1:]):
        m=np.load(f"cyc_m_{q}.npy"); n=len(m)
        t=3; t0=time.time()
        while True:
            ok,I,cap=search(m,t,iters=4000 if n>3000 else 8000,restarts=4)
            if ok: print(q,"n1",n,"t",t,"cap",cap,"log2q",round(np.log2(q),2),"time",round(time.time()-t0,1),flush=True); break
            t+=1
