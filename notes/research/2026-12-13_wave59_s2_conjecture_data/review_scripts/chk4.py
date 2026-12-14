from ind import *
# Ruzsa self-distance over ALL charts; chart = line at infinity u; affine coords via projective transform
def H(c):
    c=c[c>0].astype(float); p=c/c.sum(); return float(-(p*np.log(p)).sum())
def inv_tab(F):
    return {a:int(np.where(F.M[a]==1)[0][0]) for a in range(1,F.q)}
def ruzsa_all(q,F,pts,S):
    P=np.array(pts); inv=inv_tab(F); res=[]
    SUB=np.array([[F.A[a,F.neg[b]] for b in range(q)] for a in range(q)])
    for u in pts:
        ev=lambda f,X: F.A[F.A[F.M[f[0],X[:,0]],F.M[f[1],X[:,1]]],F.M[f[2],X[:,2]]]
        forms=[(1,0,0),(0,1,0),(0,0,1)]
        # pick two standard forms independent with u
        for a,b in [(0,1),(0,2),(1,2)]:
            M=np.array([forms[a],forms[b],u])
            # independence: check that u has nonzero coord outside {a,b}
            c=3-a-b
            if u[c]!=0: break
        X=P[S]; w=ev(u,X); keep=w!=0; X=X[keep]; w=w[keep]
        iw=np.array([inv[int(t)] for t in w])
        xs=F.M[ev(forms[a],X),iw]; ys=F.M[ev(forms[b],X),iw]
        dx=SUB[xs[:,None],xs[None,:]]; dy=SUB[ys[:,None],ys[None,:]]
        cnt=np.bincount((dx*q+dy).ravel(),minlength=q*q)
        res.append(H(cnt)-math.log(len(xs)))
    return np.array(res)
rng=random.Random(7)
for name,nr in [('cap_q27_C4',3),('cap_q29_C6',2),('cap_q37_C6',2)]:
    q,S=loadset(name); F,pts,lines=plane(q)
    r=ruzsa_all(q,F,pts,S); r.sort()
    rr=[np.sort(ruzsa_all(q,F,pts,rng.sample(range(len(pts)),len(S))))[:2] for _ in range(nr)]
    print(name,'charts',len(r),'witness min2',np.round(r[:2],3),'random min2 (all charts)',[np.round(x,3).tolist() for x in rr],flush=True)
