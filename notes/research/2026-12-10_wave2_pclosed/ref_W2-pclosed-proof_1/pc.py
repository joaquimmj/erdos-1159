import json,sys
sys.path.insert(0,'../W2-pclosed-proof')
from pgp import build,loads
from collections import Counter,defaultdict
def mul(A,B,p):
    R=defaultdict(int)
    for (i,j),a in A.items():
        for (k,l),b in B.items(): R[(i+k,j+l)]=(R[(i+k,j+l)]+a*b)%p
    return {k:v for k,v in R.items() if v}
def add(A,B,p,s=1):
    R=dict(A)
    for k,v in B.items(): R[k]=(R.get(k,0)+s*v)%p
    return {k:v for k,v in R.items() if v}
def diffT(A,p): return {(i-1,j):i*c%p for (i,j),c in A.items() if i and i*c%p}
def diffm(A,p): return {(i,j-1):j*c%p for (i,j),c in A.items() if j and j*c%p}
def affchart(S,p,P,Lines):
    # own normalisation: pick Q in S on a tangent line l; projective map: z'=l, Q->(0,1,0)
    ld=loads(S,Lines); s=set(S)
    for Qi in S:
        tl=[li for li,L in enumerate(Lines) if ld[li]==1 and Qi in L]
        if tl: break
    l=P[tl[0]]; q=P[Qi]
    dot=lambda u,v: sum(a*b for a,b in zip(u,v))%p
    import itertools
    for xf in itertools.product(range(p),repeat=3):
        if not any(xf) or dot(xf,q): continue
        for yf in [(1,0,0),(0,1,0),(0,0,1)]:
            if dot(yf,q)==0: continue
            import numpy as np
            M=[xf,yf,l]
            det=round(np.linalg.det(np.array(M,dtype=float)))%p
            if det:
                aff=[]
                for i in S:
                    if i==Qi: continue
                    v=P[i]; X,Y,Z=dot(M[0],v),dot(M[1],v),dot(M[2],v)
                    iz=pow(Z,-1,p); aff.append((X*iz%p,Y*iz%p))
                return aff
def GK(aff,p):
    # H = prod (T + a m - b): line {y = ... } dual param; reduce mod (T^p-T, m^p-m)
    H={(0,0):1}
    for a,b in aff: H=mul(H,{(1,0):1,(0,1):a,(0,0):(-b)%p},p)
    G=defaultdict(int); K=defaultdict(int); R=dict(H)
    while True:
        big=[k for k in R if k[0]>=p or k[1]>=p]
        if not big: break
        k=max(big,key=lambda x:(x[0]+x[1],x)); c=R.pop(k); i,j=k
        if i>=p:
            G[(i-p,j)]=(G[(i-p,j)]+c)%p; R[(i-p+1,j)]=(R.get((i-p+1,j),0)+c)%p
        else:
            K[(i,j-p)]=(K[(i,j-p)]+c)%p; R[(i,j-p+1)]=(R.get((i,j-p+1),0)+c)%p
        R={a:b for a,b in R.items() if b}
    assert not R, "remainder nonzero"
    return {k:v for k,v in G.items() if v},{k:v for k,v in K.items() if v}
def pclosed(v1,v2,p):
    der=lambda f: add(mul(v1,diffT(f,p),p),mul(v2,diffm(f,p),p),p)
    w1={(1,0):1}; w2={(0,1):1}
    for _ in range(p): w1=der(w1); w2=der(w2)
    D=add(mul(v1,w2,p),mul(v2,w1,p),p,-1)
    if D: return 'no'
    if w1==v1 and w2==v2: return 'vp=v'
    return 'pclosed-other'
def ratios(v1,v2,p):
    # rational affine singular points and kappa=tr^2/det -> ratio
    out=Counter()
    ev=lambda A,x,y: sum(c*pow(x,i,p)*pow(y,j,p) for (i,j),c in A.items())%p
    J=[[diffT(v1,p),diffm(v1,p)],[diffT(v2,p),diffm(v2,p)]]
    for x in range(p):
        for y in range(p):
            if ev(v1,x,y)==0 and ev(v2,x,y)==0:
                a,b,c,d=[ev(J[i][j],x,y) for i in (0,1) for j in (0,1)]
                tr=(a+d)%p; dt=(a*d-b*c)%p
                if dt==0: out['deg']+=1; continue
                k=tr*tr*pow(dt,-1,p)%p
                qs=sorted(q for q in range(1,p) if ((1+q)**2-k*q)%p==0)
                out[tuple(qs) if qs else ('k',k)]+=1
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); f=sys.argv[2]; smax=int(sys.argv[3]); P,idx,Lines=build(p)
    import pickle
    tot=Counter(); seen=set()
    for S in json.load(open(f)):
        if len(S)>smax or tuple(sorted(S)) in seen: continue
        seen.add(tuple(sorted(S)))
        s=len(S); ld=loads(S,Lines)
        mn=all(any(x in L and sum(1 for i in L if i in S)==1 for L in Lines) for x in S)
        if not mn: continue
        aff=affchart(S,p,P,Lines); G,K=GK(aff,p)
        v1={k:(-c)%p for k,c in K.items()}; v2=G
        d=max(i+j for (i,j) in list(v1)+list(v2))
        st=pclosed(v1,v2,p); r=ratios(v1,v2,p)
        t3=sum(1 for x in ld if x>=3)
        tot[(s,max(ld),d,st,tuple(sorted(r.items(),key=str)),t3)]+=1
    for k,v in sorted(tot.items(),key=str): print(k,v)
