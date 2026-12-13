import numpy as np, itertools, sys
rng=np.random.default_rng(7)
class Field:
    def __init__(s,p,r):
        s.p,s.r,s.q=p,r,p**r
        q=s.q
        vecs=[np.array([(i//p**k)%p for k in range(r)]) for i in range(q)]
        s.vecs=vecs
        idx=lambda v: int(sum(int(v[k])*p**k for k in range(r)))
        s.idx=idx
        for f in itertools.product(range(p),repeat=r):
            f=list(f)  # x^r = -sum f_k x^k  -> monic poly x^r + f
            def mulvec(a,b):
                c=np.zeros(2*r-1,int)
                for i in range(r):
                    for j in range(r): c[i+j]+=a[i]*b[j]
                for d in range(2*r-2,r-1,-1):
                    t=c[d]; c[d]=0
                    for k in range(r): c[d-r+k]-=t*f[k]
                return c[:r]%p
            if r==1: mulvec=lambda a,b: (a*b)%p
            M=np.array([[idx(mulvec(vecs[i],vecs[j])) for j in range(q)] for i in range(q)])
            if all((M[i]==1).any() for i in range(1,q)): break
        s.mul=M
        s.add=np.array([[idx((vecs[i]+vecs[j])%p) for j in range(q)] for i in range(q)])
        s.neg=np.array([idx((-vecs[i])%p) for i in range(q)])
        # trace
        tr=[]
        for t in range(q):
            acc=0; x=t
            for k in range(r):
                acc=s.add[acc,x]; 
                y=1
                for _ in range(p): y=s.mul[y,x]
                x=y
            assert acc<p  # in prime field: index < p means vec=(c,0,..)
            tr.append(acc)
        s.tr=np.array(tr)
        s.inv=np.array([0]+[int(np.where(M[i]==1)[0][0]) for i in range(1,q)])
    def pw(s,x,e):
        y=1
        for _ in range(e): y=s.mul[y,x]
        return y
def Aop(F,a,b):
    q=F.q; w=np.exp(2j*np.pi/F.p); M=np.zeros((q,q),complex)
    two_a=F.add[a,a]
    for x in range(q):
        y=F.add[two_a,F.neg[x]]
        M[x,y]=w**F.tr[F.mul[b,F.add[x,F.neg[y]]]]
    return M
def ops(F):
    return {(a,b):Aop(F,a,b) for a in range(F.q) for b in range(F.q)}
def symp(F,u,v):
    (a,b),(c,d)=u,v
    return F.tr[F.add[F.mul[a,d],F.neg[F.mul[c,b]]]]
def rhoS(F,O,S):
    return sum(O[u] for u in S)/len(S)
def tn(R): ev=np.linalg.eigvalsh(R); return np.abs(ev).sum(),ev
