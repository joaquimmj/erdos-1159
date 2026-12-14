import numpy as np, itertools, json, random
def field(h, red):  # x^h = sum red[i] x^i
    q=3**h; vec=[tuple((a//3**i)%3 for i in range(h)) for a in range(q)]; idx={v:a for a,v in enumerate(vec)}
    def mul(a,b):
        r=[0]*(2*h)
        for i,x in enumerate(vec[a]):
            for j,y in enumerate(vec[b]): r[i+j]=(r[i+j]+x*y)%3
        for k in range(2*h-1,h-1,-1):
            c=r[k]; r[k]=0
            for i,t in enumerate(red): r[k-h+i]=(r[k-h+i]+c*t)%3
        return idx[tuple(r[:h])]
    M=np.array([[mul(a,b) for b in range(q)] for a in range(q)])
    A=np.array([[idx[tuple((x+y)%3 for x,y in zip(vec[a],vec[b]))] for b in range(q)] for a in range(q)])
    return q,A,M
def plane(h,red):
    q,A,M=field(h,red)
    pts=[]
    for v in itertools.product(range(q),repeat=3):
        nz=[t for t in v if t]
        if nz and nz[0]==1: pts.append(v)
    idx={p:i for i,p in enumerate(pts)}
    P=np.array(pts)
    N=len(pts); INC=np.zeros((N,N),dtype=np.int8)
    for l,L in enumerate(pts):
        s=M[L[0],P[:,0]]; s=A[s,M[L[1],P[:,1]]]; s=A[s,M[L[2],P[:,2]]]
        INC[l]=(s==0)
    return q,A,M,pts,idx,INC
def rank3(Mx):
    Mx=Mx.copy()%3; r=0; rows,cols=Mx.shape
    for c in range(cols):
        nzr=np.nonzero(Mx[r:,c])[0]
        if len(nzr)==0: continue
        p=r+nzr[0]; Mx[[r,p]]=Mx[[p,r]]
        if Mx[r,c]==2: Mx[r]=(2*Mx[r])%3
        col=Mx[:,c].copy(); col[r]=0
        nz=np.nonzero(col)[0]
        Mx[nz]=(Mx[nz]-np.outer(col[nz],Mx[r]))%3
        r+=1
        if r==rows: break
    return r
