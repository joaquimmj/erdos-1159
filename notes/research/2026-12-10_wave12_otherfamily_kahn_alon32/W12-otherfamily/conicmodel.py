# Model: PG(2,q) = PG(F_{q^3}/F_q), q prime. For each line V, m_V(z)=1 if z in k*u^2 (u in V), 0 if z=uw (u,w in V indep), else 2.
import itertools, sys, numpy as np
def irr_cubic(q):
    for a,b,c in itertools.product(range(q),repeat=3):
        if all((x**3+a*x*x+b*x+c)%q for x in range(q)): return (c,b,a)  # x^3 = -(a x^2+b x+c)
def build(q):
    c0,c1,c2=irr_cubic(q)
    def mul(u,v):
        r=[0]*5
        for i in range(3):
            for j in range(3): r[i+j]+=u[i]*v[j]
        for k in (4,3):
            t=r[k]; r[k]=0
            r[k-1]-=t*c2; r[k-2]-=t*c1; r[k-3]-=t*c0
        return tuple(x%q for x in r[:3])
    def norm(u):
        for x in u:
            if x%q:
                inv=pow(x,q-2,q); return tuple((y*inv)%q for y in u)
    pts=sorted({norm(u) for u in itertools.product(range(q),repeat=3) if any(u)})
    idx={p:i for i,p in enumerate(pts)}
    n=len(pts)
    # lines: V_r = {u: r.u=0} (dot product; any nondegenerate pairing gives all lines)
    lines=[]
    for r in pts:
        lines.append([idx[u] for u in pts if sum(a*b for a,b in zip(r,u))%q==0])
    M=np.full((n,n),2,dtype=np.int8)  # M[line][point]
    prod=[[idx[norm(mul(pts[i],pts[j]))] for j in range(n)] for i in range(n)]
    for L,V in enumerate(lines):
        for a in range(len(V)):
            for b in range(a,len(V)):
                z=prod[V[a]][V[b]]
                M[L,z]= 1 if a==b else 0
    return pts,lines,M,prod
if __name__=="__main__":
    from collections import Counter
    for q in map(int,sys.argv[1:]):
        pts,lines,M,prod=build(q)
        print(q, Counter(M[0].tolist()))
