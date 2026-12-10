import random, sys, sympy as sp
from geom import *
from delta import *
X,Y,T=sp.symbols('X Y T')
p=int(sys.argv[1]); C=int(sys.argv[2]); n=int(sys.argv[3])
rnd=random.Random(5)
P,L=lines_of(p)
on=[[] for _ in P]
for li,l in enumerate(L):
    for x in l: on[x].append(li)
done=0
while done<n:
    S,_,_=search(p,C,tries=20000,seed=rnd.randint(0,10**9),target=rnd.randint(2*p,2*p+4))
    if S is None: continue
    S=minimalize(S,L,on,rnd); s=len(S)
    for (li,w,e,lhs,rhs) in combo(S,P,L,p,C):
        if e<p-1 or s>=3*p+3-2*w: continue
        # coordinates
        l=L[li]; Sl=[x for x in l if x in S]
        Pinf=P[Sl[0]]; Q=P[[x for x in l if x!=Sl[0]][0]]
        O=P[next(i for i in range(len(P)) if i not in l)]
        A=[]
        for x in S:
            a=solve3([Q,Pinf,O],P[x],p)
            if a[2]==0: continue
            c=inv(a[2],p); A.append(((a[0]*c)%p,(a[1]*c)%p))
        assert len(A)==p+e
        R=sp.Poly(1,X,Y,modulus=p)
        for (a,b) in A: R=R*sp.Poly(X-b+a*Y,X,Y,modulus=p)
        G,rem=sp.div(R,sp.Poly(X**p-X,X,Y,modulus=p))
        # check G(X,m) = Q_m for m in M
        ok=True; ordsum=0
        D=sp.Poly(sp.discriminant(sp.Poly(G.as_expr(),X).as_expr(),X),Y,modulus=p)
        for m in range(p):
            # is direction (1,m,0) i.e. Q+m*Pinf in S?
            dirv=tuple((Q[i]+m*Pinf[i])%p for i in range(3))
            if any(norm(P[x],p)==norm(dirv,p) for x in Sl): continue
            Qm=sp.Poly(1,X,modulus=p)
            mult={}
            for (a,b) in A:
                c=(b-a*m)%p; mult[c]=mult.get(c,0)+1
            for c,k in mult.items():
                Qm=Qm*sp.Poly((X-c)**(k-1),X,modulus=p)
                ordsum+=max(k-2,0)
            Gm=sp.Poly(G.as_expr().subs(Y,m),X,modulus=p)
            if Gm!=Qm: ok=False
            # order of D at m
            Dm=sp.Poly(D.as_expr().subs(Y,Y+m),Y,modulus=p)
            o=min(mon[0] for mon in Dm.monoms()) if not Dm.is_zero else 999
            if o < sum(max(k-2,0) for k in mult.values()): ok=False; print("ORD FAIL")
        print(f"p={p} s={s} w={w} e={e} totdegG={G.total_degree()} Gspec_ok={ok} D_nonzero={not D.is_zero} degD={D.degree()} e(e-1)={e*(e-1)} sum_ord_lower={ordsum} combLHS={lhs}")
        done+=1
        break
