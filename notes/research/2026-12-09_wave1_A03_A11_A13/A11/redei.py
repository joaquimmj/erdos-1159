import sys, ast, flint
from pg import inc
def inv3(Mx,p):
    # inverse of 3x3 matrix mod p
    a=Mx; det=(a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))%p
    di=pow(det,p-2,p)
    cof=[[(a[(j+1)%3][(i+1)%3]*a[(j+2)%3][(i+2)%3]-a[(j+1)%3][(i+2)%3]*a[(j+2)%3][(i+1)%3])%p for j in range(3)] for i in range(3)]
    return [[cof[i][j]*di%p for j in range(3)] for i in range(3)], det
def minimalize(S,L,N):
    S=set(S)
    for P in sorted(S):
        T=S-{P}
        if all(T.intersection(l) for l in L): S=T
    return sorted(S)
def run(p,S,verbose=True):
    P,L=inc(p); N=len(P)
    S=minimalize(S,L,N); Ss=set(S)
    x=[len(Ss.intersection(l)) for l in L]
    Pinf=S[0]
    tang=[j for j in range(N) if x[j]==1 and Pinf in L[j]][0]
    other=[i for i in L[tang] if i!=Pinf][0]
    off=[i for i in range(N) if i not in L[tang]][0]
    B=[[P[other][r],P[Pinf][r],P[off][r]] for r in range(3)]
    Bi,det=inv3(B,p); assert det
    A=[]
    for i in S:
        if i==Pinf: continue
        v=[sum(Bi[r][c]*P[i][c] for c in range(3))%p for r in range(3)]
        assert v[2]!=0
        iz=pow(v[2],p-2,p); A.append((v[0]*iz%p,v[1]*iz%p))
    ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
    T,M=ctx.gens()
    R=ctx.from_dict({(0,0):1})
    for (a,b) in A: R=R*(T-b+M*a)
    H=T**p-T
    # divide R by H in T: use repeated reduction
    Q=ctx.from_dict({}); Rem=R
    d=Rem.to_dict()
    # long division by monic T^p - T w.r.t. T-degree
    while True:
        d=Rem.to_dict()
        top=[e for e in d if e[0]>=p]
        if not top: break
        mt=max(e[0] for e in top)
        lead=ctx.from_dict({(e[0]-p,e[1]):c for e,c in d.items() if e[0]==mt})
        Q=Q+lead; Rem=Rem-lead*H
    Sx=Rem  # should be divisible by M^p-M
    q,r=divmod(Sx, M**p-M)
    assert r==0
    n=len(A); k=n-p
    fac=Q.factor()
    return dict(p=p,s=len(S),k=k,degQ=Q.total_degree(),factors=[(str(f) if f.total_degree()<=2 else 'deg%d'%f.total_degree(),m) for f,m in fac[1]])
if __name__=="__main__":
    p=int(sys.argv[1])
    for line in open(sys.argv[2]):
        print(run(p,ast.literal_eval(line)))
