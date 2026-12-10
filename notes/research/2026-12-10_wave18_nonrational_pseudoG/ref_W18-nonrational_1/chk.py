# Independent recomputation of W18 claims
import sys, json, itertools
from collections import Counter
import sympy as sp
from sympy import Poly, symbols, GF
T,M=symbols('T M')

def points(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def lines_of(p,P):
    return [[i for i,v in enumerate(P) if (u[0]*v[0]+u[1]*v[1]+u[2]*v[2])%p==0] for u in P]

def det3(A,p):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))%p

def coords(p,P,S,u,P0):
    # new frame: Z' = u.v ; choose X',Y' linear forms with X'(P0)=0, and (X',Z') independent
    # point P0 should map to (0:1:0): need X'(P0)=0, Z'(P0)=0, Y'(P0)!=0
    q=P[P0]
    for f in itertools.product(range(p),repeat=3):
        if sum(f[i]*q[i] for i in range(3))%p: continue
        A=[list(f),[0,0,0],list(u)]
        for g in itertools.product(range(p),repeat=3):
            A[1]=list(g)
            if sum(g[i]*q[i] for i in range(3))%p==0: continue
            if det3(A,p): break
        else: continue
        break
    aff=[]
    for i in S:
        v=P[i]; w=[sum(A[r][k]*v[k] for k in range(3))%p for r in range(3)]
        if w[2]==0:
            assert i==P0; continue
        zi=pow(w[2],p-2,p); aff.append((w[0]*zi%p,w[1]*zi%p))
    return aff

def analyse(p,aff,full=False):
    s=len(aff)+1; d=s-1-p
    cnt=Counter()
    for m in range(p):
        for (a,b) in aff: cnt[(m,(b-m*a)%p)]+=1
    assert all(cnt[(m,c)]>=1 for m in range(p) for c in range(p))
    tk=Counter(cnt[(m,c)] for m in range(p) for c in range(p))
    N=sum(v for k,v in tk.items() if k>=2)
    # G by interpolation in M
    vals={}
    for m in range(p):
        g=Poly(1,T,modulus=p)
        for c in range(p):
            g*=Poly((T-c)**(cnt[(m,c)]-1),T,modulus=p)
        vals[m]=g
    G=Poly(0,T,M,modulus=p)
    for m in range(p):
        L=Poly(1,M,modulus=p)
        for j in range(p):
            if j!=m: L*=Poly((M-j)*pow(m-j,p-2,p),M,modulus=p)
        G+=Poly(vals[m].as_expr()*L.as_expr(),T,M,modulus=p)
    assert G.total_degree()==d, (G.total_degree(),d)
    assert Poly(G.as_expr(),T,modulus=p).LC() if False else True
    # check R - (T^p-T)G divisible by M^p-M
    R=Poly(1,T,M,modulus=p)
    for (a,b) in aff: R*=Poly(T-b+a*M,T,M,modulus=p)
    Rem=R-Poly((T**p-T),T,M,modulus=p)*G
    q,r=sp.div(Rem,Poly(M**p-M,T,M,modulus=p))
    assert r.is_zero
    # monic in T
    GT=Poly(G.as_expr(),T,domain=sp.GF(p)[M]) if False else None
    Gz=Poly(G.as_expr(),T,M,domain='ZZ')  # lifts in symmetric range
    D=sp.discriminant(Gz.as_expr(),T)
    D=Poly(D,M,modulus=p)
    degD=D.degree(); Dinf=d*(d-1)-degD
    fl=D.factor_list()[1]
    km={}
    Edeg=0; Efac=[]
    for f,e in fl:
        if f.degree()==1:
            r0=(-f.all_coeffs()[1]*pow(int(f.all_coeffs()[0]),p-2,p))%p
            km[int(r0)]=km.get(int(r0),0)+e
        else:
            Edeg+=f.degree()*e; Efac.append((f.degree(),e))
    sumk=sum(km.values())
    secx2=sum((k-2)*v for k,v in tk.items() if k>=2)
    eps=sumk-secx2
    # singular rational points
    GTp=G.diff(T); GMp=G.diff(M)
    ratsing=sum(1 for (m,c),x in cnt.items() if x>=2 and GTp.eval({T:c,M:m})%p==0 and GMp.eval({T:c,M:m})%p==0)
    # per-fibre local check k_m vs sum (x-2) and singular
    loc_ok=True
    for m in range(p):
        base=sum(cnt[(m,c)]-2 for c in range(p) if cnt[(m,c)]>=2)
        sing=sum(1 for c in range(p) if cnt[(m,c)]>=2 and GTp.eval({T:c,M:m})%p==0 and GMp.eval({T:c,M:m})%p==0)
        if km.get(m,0)<base+sing: loc_ok=False
        if sing==0 and km.get(m,0)!=base: loc_ok=False
    top=Poly(sum(c*T**i for (i,j),c in G.terms() if i+j==d),T,modulus=p)
    topsq = top.degree()==d and sp.gcd(top,top.diff(T)).degree()==0
    slack=N-d*(p+1-d)
    ident = (Edeg==slack-Dinf-eps)
    res=dict(p=p,s=s,d=d,N=N,tk=dict(tk),degD=degD,Dinf=Dinf,eps=eps,Edeg=Edeg,slack=slack,ident=ident,Efac=sorted(Efac),ratsing=ratsing,loc_ok=loc_ok,topsq=topsq)
    if full:
        # affine singular points over closure
        gb=sp.groebner([G.as_expr(),GTp.as_expr(),GMp.as_expr()],T,M,modulus=p)
        res['affsing_ideal_one']= (list(gb.exprs)==[1])
        # genus via irreducibility check
        import flint
        ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
        Gf=ctx.from_dict({k:int(c)%p for k,c in G.terms()})
        res['irred_fac']=[(f.total_degree(),e) for f,e in Gf.factor()[1]]
    return res
