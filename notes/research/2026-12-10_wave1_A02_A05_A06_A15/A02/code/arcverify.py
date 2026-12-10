import sys,random,itertools; sys.path.insert(0,'.')
from curvestruct import *
def check(path,trials=300):
    p,pts=load(path); q=p; A_=allpoints(p); P=np.array(pts); s=len(pts)
    Sset=set(pts); ms=monos(2); rng=random.Random(0); worst=None
    lines=[np.array(l) for l in A_]
    for _ in range(trials):
        five=rng.sample(A_,5); ker=kernel([evalrow(x,ms,p) for x in five],p)
        if len(ker)!=1: continue
        v=ker[0]; X=[x for x in A_ if sum(c*e for c,e in zip(v,evalrow(x,ms,p)))%p==0]
        if len(X)!=p+1: continue
        # nondegenerate check: no 3 collinear
        Xa=np.array(X); ok=all(np.sum((Xa@l)%p==0)<=2 for l in lines)
        if not ok: continue
        Aset=[x for x in X if x in Sset]; a=len(Aset); Aa=np.array(Aset) if Aset else np.zeros((0,3),int)
        x_=0; D=0
        for l in lines:
            j=int(np.sum((Aa@l)%p==0)) if a else 0; k=int(np.sum((P@l)%p==0)); m=k-j
            if k in (2,3): D+=1
            elif j==1 and m==3: x_+=1
        Dmax=-(s*s-(4*q+5)*s+4*(q*q+q+1))/2
        Psi=-6*a*a+(2*s+4)*a+2*Dmax
        assert Psi-6*x_>=-6*D-1e-9 and Psi-6*x_<=6*D+1e-9, (Psi,x_,D)
        assert D<=Dmax
        worst=max(worst or 0,a)
    print(path.split('/')[-1],'checked; max |S∩conic| seen',worst)
for f in ['/tmp/claude-0/s/421344227245/scratchpad/atk/A02/code/hit5.txt','/tmp/claude-0/s/421344227245/scratchpad/atk/A02/code/hit7.txt']:
    check(f,3000)
