# Numerical check of Lemma W: t conics in PG(2,q) (q odd prime), line l0 non-tangent and avoiding pairwise
# intersections => #points of l0 external to all conics >= 2^-s(q+1) - (s-2+2^{1-s})sqrt(q) - s.
import random, math, sys
import numpy as np
def eta(x,q):
    x%=q
    if x==0: return 0
    return 1 if pow(x,(q-1)//2,q)==1 else -1
def det3(M,q):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))%q
def rand_conic(q,rng):
    while True:
        M=[[0]*3 for _ in range(3)]
        for i in range(3):
            for j in range(i,3):
                M[i][j]=M[j][i]=rng.randrange(q)
        if det3(M,q): return M
def Qv(M,v,q): return sum(M[i][j]*v[i]*v[j] for i in range(3) for j in range(3))%q
def run(q,t,trials,rng):
    worst=1e9
    for _ in range(trials):
        Ms=[rand_conic(q,rng) for _ in range(t)]
        while True:
            A=[rng.randrange(q) for _ in range(3)]; B=[rng.randrange(q) for _ in range(3)]
            pts=[[ (u*A[i]+w*B[i])%q for i in range(3)] for (u,w) in [(1,x) for x in range(q)]+[(0,1)]]
            if len({tuple(p) for p in pts})<q+1 or any(all(c==0 for c in p) for p in pts): continue
            # binary forms f_i(u,w)=Q(uA+wB): coefficients
            ok=True; roots=[]
            fs=[]
            for M in Ms:
                a=Qv(M,A,q); c=Qv(M,B,q); b=(Qv(M,[A[i]+B[i] for i in range(3)],q)-a-c)%q
                disc=(b*b-4*a*c)%q
                if disc==0: ok=False;break
                fs.append((a,b,c))
            if not ok: continue
            # pairwise coprime: resultant nonzero
            def res(f,g):
                a1,b1,c1=f;a2,b2,c2=g
                return ((a1*c2-a2*c1)**2-(a1*b2-a2*b1)*(b1*c2-b2*c1))%q
            if any(res(fs[i],fs[j])==0 for i in range(t) for j in range(i)): continue
            break
        Z=0
        for p in pts:
            if all(eta(-det3(M,q)*Qv(M,p,q),q)==1 for M in Ms): Z+=1
        s=t; bound=2**-s*(q+1)-(s-2+2**(1-s))*math.sqrt(q)-s
        worst=min(worst,Z-bound)
        assert Z>=bound-1e-9,(q,t,Z,bound)
    return worst
rng=random.Random(5)
for q in [101,211,401,1009]:
    for t in [1,2,3,4,5]:
        print(q,t,"min(Z-bound)=%.2f"%run(q,t,40 if q<1000 else 10,rng),flush=True)
