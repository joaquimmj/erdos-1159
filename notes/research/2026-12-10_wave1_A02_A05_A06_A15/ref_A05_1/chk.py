import numpy as np, json, sys, math
def pts(p):
    C=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return np.array(C)
def inc(p):
    C=pts(p); M=(C@C.T)%p==0   # self-dual indexing: M[l,P]
    return M
def idx(v,p):
    x,y,z=[int(t)%p for t in v]
    if z: i=pow(z,p-2,p); return ((x*i)%p)*p+(y*i)%p
    if y: i=pow(y,p-2,p); return p*p+(x*i)%p
    return p*p+p
def analyze(S,p,M,name=""):
    q=p;N=q*q+q+1; s=len(S)
    ind=np.zeros(N,bool); ind[list(S)]=True
    L=(M&ind).sum(1)
    t=np.bincount(L,minlength=6)
    out={"name":name,"q":q,"s":s,"minL":int(L.min()),"maxL":int(L.max()),"t":[int(x) for x in t[:6]]}
    if L.min()<1 or L.max()>4: out["cap4"]=False; return out
    f=int(t[2]+t[3]); fb=-(s*s-(4*q+5)*s+4*N)/2
    out.update(f=f,boros=fb)
    a2=(M[:, L==2]).sum(1); a3=(M[:,L==3]).sum(1)  # M symmetric? lines through point P: M[P,l]? use M.T
    a2=M.T[:,:][:, :].T  # placeholder
    D2=(L==2); D3=(L==3)
    # point P on line l iff M[l,P]; lines through P: column P
    a2=M[D2].sum(0); a3=M[D3].sum(0); W=a2+2*a3
    ok0=all(((W[P]-(s-1))%3==0) if ind[P] else ((W[P]-(s-1-q))%3==0) for P in range(N))
    cov=(a2+a3)>0
    r=s%3; case='A' if r==(1-q)%3 else 'B' if r==1%3 else 'C'
    out.update(lemma0=ok0,case=case,cov_all=bool(cov.all()),cov_out=bool(cov[~ind].all()),cov_in=bool(cov[ind].all()))
    if case=='C':
        nc=(a2+a3)[~ind]; out["out_on_exactly1"]=int((nc==1).sum())
        b=(4*q-4)/3
        if t[3]==0: b=2*q-1
        if t[2]==0: b=2*q-3
        out["bound"]=b
    elif case=='B': out["bound"]=(N-s)/(q-1)
    else:
        # full pencil in D?
        isD=(L==2)|(L==3); pencil=any(isD[M[:,P]].all() for P in range(N))
        out["pencil"]=pencil; out["bound"]=min(2*q-2,q+math.sqrt(q)+1)
        out["bound_prime"]=3*(q+1)/2
    out["win"]=abs(s-(2*q+2.5))<=0.5*math.sqrt(16*q+17)
    out["bound_ok"]=f>=out["bound"]-1e-9 and (case!='A' or f>=3*(q+1)/2)
    return out
