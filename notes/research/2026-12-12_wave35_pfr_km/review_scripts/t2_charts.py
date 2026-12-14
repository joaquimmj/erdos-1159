# chart-max energy and 3-AP over ALL p^2+p+1 choices of line at infinity, witness vs random projective N-sets
from indep import *
rng=np.random.default_rng(11)
def chartstats(p,Sidx):
    P=pts_prime(p)[Sidx]; Ls=lines_prime(p)
    Es=[];As=[]
    for l in Ls:
        X,Y=chart(p,P,tuple(l))
        n=len(X); E,ap=energy_ap3(p,X,Y)
        Es.append(E/n**3*p**2/ (1) ); As.append(ap/max(n,1)**3*p**2)  # normalised by random scale n^3/p^2 ~ n^4/p^2 /n
    return np.array(Es),np.array(As)
for f in sorted(glob.glob(D+"set_q*_C*_s*.json"),key=lambda s:int(s.split('_q')[1].split('_')[0])):
    d=json.load(open(f)); p=d["q"]
    if p in (9,27) or p>31: continue
    S=d["points"]; N=len(S); t=time.time()
    E,A=chartstats(p,S)
    RE=[];RA=[];RAmin=[];REmean=[]
    for _ in range(12):
        R=rng.choice(p*p+p+1,N,replace=False)
        e,a=chartstats(p,R); RE.append(e.max()); RA.append(a.max()); RAmin.append(a.min()); REmean.append(e.mean())
    zE=(E.max()-np.mean(RE))/np.std(RE); zA=(A.max()-np.mean(RA))/np.std(RA); zAm=(A.min()-np.mean(RAmin))/np.std(RAmin)
    print(f"p={p} C={d['C']} N={N}: maxE {E.max():.3f} vs {np.mean(RE):.3f}+-{np.std(RE):.3f} (z {zE:+.1f}); meanE {E.mean():.3f} vs {np.mean(REmean):.3f}; maxAP {A.max():.3f} vs {np.mean(RA):.3f} (z {zA:+.1f}); minAP z {zAm:+.1f}  [{time.time()-t:.0f}s]",flush=True)
