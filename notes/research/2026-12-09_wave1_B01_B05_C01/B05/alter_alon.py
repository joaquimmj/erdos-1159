import sys, math, numpy as np
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pgfast import incidence
# Alon family: block A_l = random rho-subset of line l. Same local search.
def build(L, rho, rng):
    N=L.shape[0]
    keep = rng.random(L.shape) < rho
    blocks=[L[l][keep[l]] for l in range(N)]
    inc=[[] for _ in range(N)]
    for l,b in enumerate(blocks):
        for P in b: inc[P].append(l)
    return blocks,[np.array(x,dtype=np.int64) for x in inc]
def attempt(blocks,inc,k,dens,rng,maxit):
    N=len(blocks)
    inS=rng.random(N)<dens
    load=np.array([inS[b].sum() for b in blocks],dtype=np.int32)
    for it in range(maxit):
        over=np.nonzero(load>k)[0]; empty=np.nonzero(load==0)[0]
        if len(over)==0 and len(empty)==0: return True,int(inS.sum())
        if len(over):
            l=over[rng.integers(len(over))]; pts=blocks[l][inS[blocks[l]]]
            cost=np.array([(load[inc[P]]==1).sum() for P in pts])+rng.random(len(pts))*0.5
            P=pts[int(np.argmin(cost))]; inS[P]=False; load[inc[P]]-=1
        else:
            l=empty[rng.integers(len(empty))]; pts=blocks[l]
            if len(pts)==0: return False,0
            sc=np.array([load[inc[P]].max()*1000-(load[inc[P]]==0).sum() for P in pts])+rng.random(len(pts))
            P=pts[int(np.argmin(sc))]; inS[P]=True; load[inc[P]]+=1
    return False,int(inS.sum())
if __name__=="__main__":
    rho=float(sys.argv[2])
    for p in [int(x) for x in sys.argv[1].split(',')]:
        L=incidence(p)
        for k in range(3,40):
            ok=0
            for r in range(4):
                rng=np.random.default_rng(r+7*p)
                bl,inc=build(L,rho,rng)
                s,m=attempt(bl,inc,k,math.log(p)/(rho*p),rng,20*p*p); ok+=s
            if ok>=2: print(f"Alon rho={rho} p={p} k={k} ({ok}/4) k/lnp={k/math.log(p):.2f}",flush=True); break
