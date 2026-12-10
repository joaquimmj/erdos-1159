import json,sys,itertools
from collections import Counter,defaultdict
import sympy as sp
def norm(v,p):
    for i in range(3):
        if v[i]%p:
            inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
def allpts(p):
    S=set()
    for v in itertools.product(range(p),repeat=3):
        if any(v): S.add(norm(v,p))
    return sorted(S)
def on(u,v,p): return sum(a*b for a,b in zip(u,v))%p==0
def analyse(p,S,doG=False):
    P=allpts(p); S=[norm(x,p) for x in S]; Ss=set(S); s=len(S)
    lines=P
    ld={u:sum(on(u,x,p) for x in S) for u in lines}
    assert min(ld.values())>=1, 'not blocking'
    cap=max(ld.values())
    defect=[u for u in lines if ld[u] in (2,3)]
    # D>=q-1
    D=len(defect)
    # Lemma 0 concurrency: is there a point on all defect lines
    conc=[X for X in P if all(on(u,X,p) for u in defect)]
    # clean points
    def clean(X): return all(ld[u] in (1,4) for u in lines if on(u,X,p))
    viol=0;pairs=0;mincl=99;maxcl=-1
    for u in lines:
        if ld[u]!=1: continue
        P0=[x for x in S if on(u,x,p)][0]
        nc=sum(1 for X in P if on(u,X,p) and X!=P0 and clean(X))
        pairs+=1; maxcl=max(maxcl,nc)
        if s<=2*p and nc>s-p-1: viol+=1
    res=dict(p=p,s=s,cap=cap,D=D,Dlb=p-1,Dformula=(6*p-4+5*(s-2*p)-(s-2*p)**2)/2,concurrent=len(conc),pairs=pairs,maxclean=maxcl,bound=s-p-1,viol=viol)
    return res
def redeiG(p,S):
    # choose a tangent line, map to z=0 with P0 -> (0,1,0)
    P=allpts(p); S=[norm(x,p) for x in S]
    ld={u:sum(on(u,x,p) for x in S) for u in P}
    u=[v for v in P if ld[v]==1][0]
    P0=[x for x in S if on(u,x,p)][0]
    e1=[v for v in P if on(u,v,p) and v!=P0][0]
    e3=[v for v in P if not on(u,v,p)][0]
    B=sp.Matrix([[e1[i],P0[i],e3[i]] for i in range(3)])
    Bi=B.inv_mod(p)
    aff=[]
    for x in S:
        w=[int(t)%p for t in Bi*sp.Matrix(x)]
        if w[2]==0: assert w[0]==0; continue
        zi=pow(w[2],p-2,p); aff.append((w[0]*zi%p,w[1]*zi%p))
    T,M=sp.symbols('T M')
    R=sp.Poly(1,T,M,modulus=p)
    for a,b in aff: R=R*sp.Poly(T+a*M-b,T,M,modulus=p)
    # reduce
    r=defaultdict(int)
    for (i,j),c in R.terms(): r[(i,j)]=int(c)%p
    G=defaultdict(int)
    while True:
        ks=[k for k,c in r.items() if c and (k[0]>=p or k[1]>=p)]
        if not ks: break
        k=max(ks,key=lambda k:(k[0]+k[1],k)); c=r.pop(k); i,j=k
        if i>=p: G[(i-p,j)]+=c; r[(i-p+1,j)]=(r[(i-p+1,j)]+c)%p
        else: r[(i,j-p+1)]=(r[(i,j-p+1)]+c)%p
    assert not any(c%p for c in r.values())
    Gp=sum((c%p)*T**i*M**j for (i,j),c in G.items() if c%p)
    return aff,Gp,T,M
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f.endswith('.txt'):
            pts=[tuple(map(int,l.split())) for l in open(f) if l.strip() and not l.startswith('#')]; p=11
        else:
            d=json.load(open(f)); p=d['p']; P=allpts(p) 
            pts=d['points']
            if isinstance(pts[0],int):
                # index format unknown; skip
                print('index format',f); continue
        print(f.split('/')[-1],analyse(p,pts))
