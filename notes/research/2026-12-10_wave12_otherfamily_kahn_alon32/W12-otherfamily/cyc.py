# cyclic model: Z_{n1} = K^*/k^*, K=F_{q^3}, q odd prime. m0 pattern for base line V0.
import sys, numpy as np, itertools
from conicmodel import irr_cubic
def primitive_cubic(q):
    fs=[];n=q**3-1;d=2;x=n
    while d*d<=x:
        if x%d==0: fs.append(d)
        while x%d==0: x//=d
        d+=1
    if x>1: fs.append(x)
    for a,b,c in itertools.product(range(q),repeat=3):
        if not all((t**3+a*t*t+b*t+c)%q for t in range(q)): continue
        coef=(c,b,a)
        # check x primitive
        def mul(u,v):
            r=[0]*5
            for i in range(3):
                for j in range(3): r[i+j]+=u[i]*v[j]
            for k in (4,3):
                t=r[k]; r[k]=0; r[k-1]-=t*a; r[k-2]-=t*b; r[k-3]-=t*c
            return tuple(z%q for z in r[:3])
        def pw(e):
            res=(1,0,0); base=(0,1,0)
            while e:
                if e&1: res=mul(res,base)
                base=mul(base,base); e>>=1
            return res
        if all(pw(n//f)!=(1,0,0) for f in fs): return (a,b,c)
def pattern(q):
    a,b,c=primitive_cubic(q)
    n=q**3-1; n1=q*q+q+1
    # powers of theta: vectors
    vec=np.zeros((n,3),dtype=np.int64); cur=np.array([1,0,0])
    for i in range(n):
        vec[i]=cur
        t=cur[2]; cur=np.array([0,cur[0],cur[1]])-t*np.array([c,b,a]); cur%=q
    code=vec[:,0]+q*vec[:,1]+q*q*vec[:,2]
    log=np.full(q**3,-1,dtype=np.int64); log[code]=np.arange(n)
    # V0 = {u : u_0 coordinate == 0}?  that's a 2-dim k-subspace: span(theta, theta^2)
    V0=[log[(x*q+y*q*q)] % n1 for x in range(q) for y in range(q) if (x,y)!=(0,0)]
    V0=sorted(set(V0)); assert len(V0)==q+1
    m=np.full(n1,2,dtype=np.int8)
    for i in range(len(V0)):
        for j in range(i,len(V0)):
            m[(V0[i]+V0[j])%n1]= 1 if i==j else 0
    return m
if __name__=="__main__":
    q=int(sys.argv[1]); m=pattern(q)
    from collections import Counter; print(q,Counter(m.tolist()))
    np.save(f"cyc_m_{q}.npy",m)
