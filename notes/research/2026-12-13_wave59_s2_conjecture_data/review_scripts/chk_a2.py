# Independent test of Theorem A2's algebra (prime p only).
import sys, random, itertools; sys.path.insert(0,'.')
from mypg import *
random.seed(1)
def padd(a,b,p):
    n=max(len(a),len(b)); r=[0]*n
    for i,x in enumerate(a): r[i]=(r[i]+x)%p
    for i,x in enumerate(b): r[i]=(r[i]+x)%p
    return r
def pmul(a,b,p):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def psc(a,c,p): return [(x*c)%p for x in a]
def peval(a,y,p):
    r=0
    for x in reversed(a): r=(r*y+x)%p
    return r
def deg(a):
    for i in range(len(a)-1,-1,-1):
        if a[i]%1!=0 or a[i]: return i
    return -1
def setup(p,S,G,line,V):
    # coordinates: map line -> z=0 and V -> (0,1,0) via a projectivity; simpler: choose line with z=0 already by
    # applying a random collineation that sends 'line' to z=0 and V to (0,1,0).
    import numpy as np
    pts=[G.P[i] for i in S]
    lp=[G.P[i] for i in np.nonzero(G.I[line])[0]]
    # basis: V, another point W on line, and a point O off line
    W=[q for q in lp if q!=G.P[V]][0]
    O=[G.P[i] for i in range(G.N) if not G.I[line,i]][0]
    # matrix M with columns W->(1,0,0), V->(0,1,0), O->(0,0,1): coords of x in basis (W,V,O)
    from sympy import Matrix
    B=Matrix([list(W),list(G.P[V]),list(O)]).T
    Binv=B.inv_mod(p)
    out=[]
    for q in pts:
        v=Binv*Matrix(q); v=[int(t)%p for t in v]
        out.append(tuple(v))
    return out
def test(p,S,G,k,ntest=30):
    import numpy as np
    x=G.loads(S); ok=0; bad=0; spur_mult=set()
    lines=list(range(G.N)); random.shuffle(lines)
    for line in lines[:ntest]:
        onl=[i for i in S if G.I[line,i]]
        if not onl: continue
        V=onl[0]
        co=setup(p,S,G,line,V)
        A=[(a/1,b) for (a,b,z) in [(c[0],c[1],c[2]) for c in co] if z!=0]
        A=[]; dirs_in_S=set()
        for (a,b,z) in co:
            if z==0:
                if a%p: dirs_in_S.add(b*pow(a,-1,p)%p)
            else:
                iz=pow(z,-1,p); A.append((a*iz%p,b*iz%p))
        e=len(A)-p
        M=[m for m in range(p) if m not in dirs_in_S]
        n={m:[0]*p for m in M}
        for (a,b) in A:
            for m in M: n[m][(b-m*a)%p]+=1
        assert all(1<=v<=k+1 for m in M for v in n[m])
        eps={m:[(v-1)%k for v in n[m]] for m in M}
        mu={m:[((v-1)+(k-1)*((v-1)%k))//k for v in n[m]] for m in M}
        dm={m:sum(eps[m]) for m in M}
        # group by d_m, pick pairs
        byd={}
        for m in M: byd.setdefault(dm[m],[]).append(m)
        for d0,ms in byd.items():
            if len(ms)<2: continue
            m1,m2=random.sample(ms,2)
            def E(m):
                poly=[1]
                for c in range(p):
                    for _ in range(eps[m][c]): poly=pmul(poly,[(-c)%p,1],p)
                return poly  # coeffs low->high in X
            E1,E2=E(m1),E(m2)
            # Phi as polynomial in X with coefficients in F_p[Y]: phi[j] = coefficient of X^j (list in Y)
            inv=pow((m2-m1)%p,-1,p)
            Phi=[]
            for j in range(d0+1):
                a1=E1[j]; a2=E2[j]
                # a1 + (Y-m1)*inv*(a2-a1)
                Phi.append([ (a1 - m1*inv*(a2-a1))%p, (inv*(a2-a1))%p ])
            # check total degree: coefficient of X^{d0-i} has Y-degree <= i
            assert all(deg(Phi[d0-i])<=i for i in range(d0+1))
            # elementary symmetric of roots of Phi: e_i = (-1)^i * coef X^{d0-i}
            el=[[1]]+[psc(Phi[d0-i],(-1)**i%p,p) for i in range(1,d0+1)]
            h=(e+(k-1)*d0)//k
            assert (e+(k-1)*d0)%k==0
            if not(1<=h<=p-2): continue
            # power sums of roots p_j^Phi for j<=h via Newton (no division)
            ps=[None]
            for j in range(1,h+1):
                acc=[]
                for i in range(1,j):
                    if i<=d0: acc=padd(acc,psc(pmul(el[i],ps[j-i],p),(-1)**(i-1)%p,p),p)
                if j<=d0: acc=padd(acc,psc(el[j],((-1)**(j-1)*j)%p,p),p)
                ps.append(acc)
            # pi_j(Y)=sum (b-aY)^j
            pis=[None]
            for j in range(1,h+1):
                acc=[]
                for (a,b) in A:
                    t=[1]
                    for _ in range(j): t=pmul(t,[b%p,(-a)%p],p)
                    acc=padd(acc,t,p)
                pis.append(acc)
            ik=pow(k,-1,p)
            P=[None]+[psc(padd(pis[j],psc(ps[j],k-1,p),p),ik,p) for j in range(1,h+1)]
            # elementary from power sums: i e_i = sum_{l=1}^i (-1)^{l-1} e_{i-l} P_l
            ee=[[1]]
            for i in range(1,h+1):
                acc=[]
                for l in range(1,i+1): acc=padd(acc,psc(pmul(ee[i-l],P[l],p),(-1)**(l-1)%p,p),p)
                ee.append(psc(acc,pow(i,-1,p),p))
            assert all(deg(ee[i])<=i for i in range(h+1))
            for m in (m1,m2):
                Hm=[0]*(h+1)
                for i in range(h+1): Hm[h-i]=((-1)**i*peval(ee[i],m,p))%p
                tgt=[1]
                for c in range(p):
                    for _ in range(mu[m][c]): tgt=pmul(tgt,[(-c)%p,1],p)
                if Hm==tgt: ok+=1
                else: bad+=1
    return ok,bad
S_all,pl=sets()
for lab,q,S in S_all:
    if q in (9,27) or q>13: continue
    G=pl(q); C=int(G.loads(S).max())
    print(lab,q,'C',C,'(ok,bad)=',test(q,S,G,C-1))
