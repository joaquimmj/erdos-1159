import sys, math, numpy as np
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pgfast import incidence
def attempt(L, k, lam, rng, maxit=200000):
    N,q1=L.shape; q=q1-1
    inS = rng.random(N) < lam/q
    load = inS[L].sum(1).astype(np.int32)   # self-dual indexing: lines through point P = L[P]
    for it in range(maxit):
        over = np.nonzero(load>k)[0]; empty=np.nonzero(load==0)[0]
        if len(over)==0 and len(empty)==0: return True, int(inS.sum())
        if len(over):
            l = over[rng.integers(len(over))]
            pts = L[l][inS[L[l]]]
            # cost of deleting P = number of lines through P with load 1 (would become empty)
            cost = [(load[L[P]]==1).sum() for P in pts]
            P = pts[int(np.argmin(np.array(cost)+rng.random(len(pts))*0.5))]
            inS[P]=False; load[L[P]]-=1
        else:
            l = empty[rng.integers(len(empty))]
            pts = L[l]
            sc = np.array([load[L[P]].max()*1000 - (load[L[P]]==0).sum() for P in pts]) + rng.random(len(pts))
            P = pts[int(np.argmin(sc))]
            inS[P]=True; load[L[P]]+=1
    return False, int(inS.sum())
if __name__=="__main__":
    for p in [int(x) for x in sys.argv[1].split(',')]:
        L=incidence(p); res=[]
        for k in range(3,40):
            ok=0; sz=[]
            for r in range(4):
                s,m=attempt(L,k,math.log(p),np.random.default_rng(r+100*p),maxit=20*p*p)
                ok+=s; sz.append(m)
            if ok>=2:
                print(f"p={p} k={k} ({ok}/4) size/p={np.mean(sz)/p:.2f} e*lnp={math.e*math.log(p):.2f} k/lnp={k/math.log(p):.2f}",flush=True); break
