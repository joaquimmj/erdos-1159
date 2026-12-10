import numpy as np
# AG(2,p) + line at infinity. Affine point (x,y). Lines: y=mx+b (m in 0..p-1), x=c, l_inf.
# Points at infinity: slope m -> index m ; vertical -> index p.
def loads(p, X, Y, inf=()):
    X=np.asarray(X,dtype=np.int64)%p; Y=np.asarray(Y,dtype=np.int64)%p
    pts=np.unique(X*p+Y); X=pts//p; Y=pts%p
    L=np.empty((p,p),dtype=np.int64)
    for m in range(p):
        L[m]=np.bincount((Y-m*X)%p,minlength=p)
    V=np.bincount(X,minlength=p)
    inf=set(inf)
    for m in inf:
        if m==p: V+=1
        else: L[m]+=1
    Linf=len(inf)
    return L,V,Linf,len(pts)
def stats(p,X,Y,inf=()):
    L,V,Li,n=loads(p,X,Y,inf)
    allv=np.concatenate([L.ravel(),V,[Li]])
    return dict(n=n+len(set(inf)),mx=int(allv.max()),empty=int((allv==0).sum()),
                hist=np.bincount(allv).tolist())
def repair(p,X,Y,C,inf=(),maxit=100000):
    """greedy: add points covering most empty lines without exceeding C. returns (success,X,Y,inf)"""
    X=list(np.asarray(X)%p); Y=list(np.asarray(Y)%p); inf=set(inf)
    L,V,Li,n=loads(p,X,Y,inf)
    if max(L.max(),V.max(),Li)>C: return False,None
    xs=np.arange(p)[:,None]; ys=np.arange(p)[None,:]
    idx=[(ys - m*xs)%p for m in range(p)]  # b index for each m, shape p x p
    while True:
        Em=(L==0); Ev=(V==0); Einf=(Li==0)
        tot=Em.sum()+Ev.sum()+Einf
        if tot==0: return True,(np.array(X),np.array(Y),inf)
        full=(L>=C); fullv=(V>=C)
        E=np.zeros((p,p),dtype=np.int64); F=np.zeros((p,p),dtype=bool)
        for m in range(p):
            E+=Em[m][idx[m]]; F|=full[m][idx[m]]
        E+=Ev[:,None]; F|=fullv[:,None]
        S=set(zip(X,Y))
        E=np.where(F,-1,E)
        for (a,b) in S: E[a,b]=-1
        best=E.max(); bx,by=np.unravel_index(E.argmax(),E.shape)
        # infinity candidates
        bi=None;bie=-1
        if Li<C:
            for m in range(p+1):
                if m in inf: continue
                if m<p:
                    if L[m].max()>=C: continue
                    e=Em[m].sum()+Einf
                else:
                    if V.max()>=C: continue
                    e=Ev.sum()+Einf
                if e>bie: bie=e;bi=m
        if max(best,bie)<=0: return False,None
        if bie>best:
            inf.add(bi); Li+=1
            if bi<p: L[bi]+=1
            else: V+=1
        else:
            X.append(bx);Y.append(by)
            for m in range(p): L[m,(by-m*bx)%p]+=1
            V[bx]+=1
def mincap(p,X,Y,inf=(),Cmax=30):
    s=stats(p,X,Y,inf)
    for C in range(max(s['mx'],2),Cmax):
        ok,res=repair(p,X,Y,C,inf)
        if ok: return C,len(res[0])+len(res[2])
    return None,None
