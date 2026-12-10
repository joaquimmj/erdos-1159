# numeric configuration of lines + conics in P^2(C); compute singular points, check ordinarity, evaluate G.
import numpy as np, itertools
def line_line(l,m):
    p=np.cross(l,m); return [p/np.linalg.norm(p)]
def conic_mat(q):
    return np.array([[q[0],q[3]/2,q[5]/2],[q[3]/2,q[1],q[4]/2],[q[5]/2,q[4]/2,q[2]]])
def line_conic(l,M):
    u,s,vh=np.linalg.svd(l.reshape(1,3)); P=vh[1].conj(); Q=vh[2].conj()
    A=P@M@P; B=2*(P@M@Q); C=Q@M@Q
    r=np.roots([A,B,C]) if abs(A)>1e-12 else np.array([])
    pts=[t*P+Q for t in r]
    if abs(A)<=1e-12: pts.append(P)
    if len(pts)==2 and np.linalg.norm(np.cross(pts[0]/np.linalg.norm(pts[0]),pts[1]/np.linalg.norm(pts[1])))<1e-6: raise ValueError("tangent line")
    return [p/np.linalg.norm(p) for p in pts]
def conic_conic(M,N):
    # pencil: find degenerate member M + t N, det=0, split into lines, intersect with M
    # numeric: solve via resultant -- simpler: random line pencil approach; use eigen trick
    cs=np.poly1d([0])
    # det(M + tN) cubic in t: sample
    ts=np.array([0,1,-1,2]); ds=[np.linalg.det(M+t*N) for t in ts]
    co=np.polyfit(ts,ds,3); roots=np.roots(co)
    t=roots[np.argmin([abs(np.linalg.det(M+r*N)) for r in roots])]
    D=M+t*N
    # degenerate conic: split into two lines: D = (l m^T + m l^T)/2
    w,v=np.linalg.eigh(D) if np.allclose(D,D.T.conj()) else np.linalg.eig(D)
    # general splitting: adjugate method
    B=-adj(D)
    i=np.argmax(abs(np.diag(B)))
    if abs(B[i,i])<1e-14: raise ValueError("double line")
    beta=np.sqrt(B[i,i]); p=B[:,i]/beta
    Cx=np.array([[0,p[2],-p[1]],[-p[2],0,p[0]],[p[1],-p[0],0]])
    A=D+Cx  # rank 1 = l m^T
    j,k=np.unravel_index(np.argmax(abs(A)),A.shape)
    l=A[j,:]; m=A[:,k]
    pts=[]
    for ln in (l,m):
        pts+=line_conic(ln,M)
    return pts
def adj(A):
    return np.array([[ (A[(j+1)%3][(i+1)%3]*A[(j+2)%3][(i+2)%3]-A[(j+1)%3][(i+2)%3]*A[(j+2)%3][(i+1)%3]) for j in range(3)] for i in range(3)])
def build(lines,conics,tol=1e-7):
    comps=[('L',l/np.linalg.norm(l)) for l in lines]+[('C',M/np.linalg.norm(M)) for M in conics]
    def on(c,p):
        return abs(c[1]@p)<tol if c[0]=='L' else abs(p@c[1]@p)<tol
    raw=[]
    for i,j in itertools.combinations(range(len(comps)),2):
        A,B=comps[i],comps[j]
        if A[0]=='L' and B[0]=='L': ps=line_line(A[1],B[1])
        elif A[0]=='L': ps=line_conic(A[1],B[1])
        elif B[0]=='L': ps=line_conic(B[1],A[1])
        else: ps=conic_conic(A[1],B[1])
        exp=(1 if A[0]=='L' else 2)*(1 if B[0]=='L' else 2)
        # distinctness
        for x,y in itertools.combinations(ps,2):
            if np.linalg.norm(np.cross(x,y))<1e-6: raise ValueError("non-transversal %s %s"%(i,j))
        raw+=ps
    pts=[]
    for p in raw:
        for q in pts:
            if np.linalg.norm(np.cross(p,q))<1e-6: break
        else: pts.append(p)
    S=[frozenset(i for i,c in enumerate(comps) if on(c,p)) for p in pts]
    deg=[1 if c[0]=='L' else 2 for c in comps]
    # Bezout check: each pair appears in exactly deg_i deg_j points
    from collections import Counter
    cnt=Counter()
    for s in S:
        for x,y in itertools.combinations(sorted(s),2): cnt[(x,y)]+=1
    for i,j in itertools.combinations(range(len(comps)),2):
        assert cnt[(i,j)]==deg[i]*deg[j],("bezout fail",i,j,cnt[(i,j)])
    return deg,S
def G_eval(deg,S,w):
    G=3*sum(w[a]*deg[a]*(deg[a]-1) for a in range(len(deg)))-sum(w[a]*deg[a] for a in range(len(deg)))**2
    for s in S:
        W=sum(w[a] for a in s)
        if len(s)==2:
            x,y=[w[a] for a in s]
            unbl=3*x*y; bl=0.75*W*W+max(0,W/2-1,-(W/2-2))**2*0+ (min(max(2-W/2,0),1)+W/2-2)**2
            G+=min(unbl,bl)
        else:
            b=min(max(2-W/2,0),1); G+=0.75*W*W+(b+W/2-2)**2
    return G
