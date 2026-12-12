from t3lib import *
rng=np.random.default_rng(9)
def bohr_raw(p,X,Y):
    N=len(X); best=0; bestfix=0
    for a in range(p):
        for b in range(p):
            if a==0 and b==0: continue
            c=np.bincount((a*X+b*Y)%p,minlength=p).astype(float)
            cs=np.concatenate([[0],np.cumsum(np.concatenate([c,c]))])
            for Lg in range(1,p):
                s=cs[Lg:Lg+p]-cs[:p]; ex=s.max()-Lg*N/p
                best=max(best,ex/Lg)            # relative density excess per line
                bestfix=max(bestfix,ex/np.sqrt(Lg*(1-Lg/p)*N/p))  # Poisson-normalised, set-independent
    return best,bestfix
for f in ["set_q11_C5_s1.json","set_q13_C5_s1.json","set_q13_C6_s1.json","set_q23_C6_s1.json","set_q31_C6_s2.json"]:
    d=json.load(open(D+f)); p=d["q"]; X,Y=affine_min(p,d["points"]); n=len(X)
    w=bohr_raw(p,X,Y); r=np.array([bohr_raw(p,*(lambda R:(R//p,R%p))(rng.choice(p*p,n,replace=False))) for _ in range(40)])
    for k,name in ((0,"raw excess/len"),(1,"fixed-norm z")):
        print(f"{f} {name}: {w[k]:.3f} vs {r[:,k].mean():.3f}+-{r[:,k].std():.3f} z={(w[k]-r[:,k].mean())/r[:,k].std():+.2f}",flush=True)
