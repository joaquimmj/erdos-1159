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
            for Lg in range(1,p):
                s=cs[Lg:Lg+p]-cs[:p]; z=(s.max()-Lg*N/p)/np.sqrt(Lg*v*(1-Lg/p)); best=max(best,z)
    return best
# (a) Bohr rank-1 at p=11,13 with 60 random samples (memo used 5)
for f in ["set_q11_C5_s1.json","set_q13_C5_s1.json","set_q13_C6_s1.json"]:
    d=json.load(open(D+f)); p=d["q"]; X,Y=affine_min(p,d["points"]); n=len(X)
    w=bohr1(p,X,Y); r=[]
    for _ in range(60):
        R=rng.choice(p*p,n,replace=False); r.append(bohr1(p,R//p,R%p))
    r=np.array(r); print(f"bohr1 {f}: {w:.3f} vs {r.mean():.3f}+-{r.std():.3f} z={(w-r.mean())/r.std():+.2f} frac_random>=w {np.mean(r>=w):.3f}",flush=True)
# (b) Prop 1.2 numeric check of identity hhat(u,v)= q*sum_{x=u/v} psi(-v y)
p=31; d=json.load(open(D+"set_q31_C6_s2.json")); X,Y=affine_min(p,d["points"])
H=np.zeros((p,p))
for x,y in zip(X,Y):
    for m in range(p): H[m,(y-m*x)%p]+=1
Hh=np.fft.fft2(H); err=0
for u in range(p):
    for v in range(p):
        if v==0:
            pred = len(X) if u==0 else 0
        else:
            x0=(u*pow(v,p-2,p))%p
            pred=p*sum(np.exp(-2j*np.pi*v*y/p) for xx,y in zip(X,Y) if xx==x0)
        err=max(err,abs(Hh[u,v]-pred)) if (u,v)!=(0,0) else err
print("Prop1.2 identity max err",err, " max|hhat|/q^2",np.sort(np.abs(Hh).ravel())[-2]/p**2," C/q",6/p)
