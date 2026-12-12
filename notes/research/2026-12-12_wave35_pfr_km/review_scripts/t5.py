# NEW probe: are the dense LEVEL SETS {h=k} of the dual load function Fourier-uniform? (memo Prop 1.2 controls only h itself)
from t3lib import *
rng=np.random.default_rng(3)
def hfun(p,X,Y):
    H=np.zeros((p,p),dtype=int)
    for x,y in zip(X,Y):
        H[np.arange(p),(y-np.arange(p)*x)%p]+=1
    return H
def lvstats(p,H,K):
    out=[]
    for k in range(0,K+1):
        Lk=(H==k).astype(float); n=Lk.sum()
        if n==0: out.append(np.nan); continue
        a=np.abs(np.fft.fft2(Lk)).ravel(); a=np.sort(a)[-2]
        out.append(a/np.sqrt(n))
    a=np.abs(np.fft.fft2(H*H-np.mean(H*H))).ravel()
    out.append(np.max(a)/p)   # h^2 nonlinear
    return np.array(out)
for f in ["set_q31_C6_s2.json","set_q43_C7_s2.json","set_q61_C7_s2.json"]:
    d=json.load(open(D+f)); p=d["q"]; C=d["C"]; X,Y=affine_min(p,d["points"]); n=len(X)
    w=lvstats(p,hfun(p,X,Y),C)
    # baseline 1: random N-sets; baseline 2: random sets with the SAME level-set sizes (pure density baseline)
    r=np.array([lvstats(p,hfun(p,*(lambda R:(R//p,R%p))(rng.choice(p*p,n,replace=False))),C) for _ in range(30)])
    H=hfun(p,X,Y); r2=[]
    for _ in range(30):
        Hp=rng.permutation(H.ravel()).reshape(p,p); r2.append(lvstats(p,Hp,C))
    r2=np.array(r2)
    for k in range(C+2):
        lab = f"h={k}" if k<=C else "h^2"
        print(f"{f} {lab:5s} wit {w[k]:.3f}  randset {np.nanmean(r[:,k]):.3f}+-{np.nanstd(r[:,k]):.3f}  shuffled {np.nanmean(r2[:,k]):.3f}+-{np.nanstd(r2[:,k]):.3f}  z_shuf {(w[k]-np.nanmean(r2[:,k]))/np.nanstd(r2[:,k]):+.1f}",flush=True)
