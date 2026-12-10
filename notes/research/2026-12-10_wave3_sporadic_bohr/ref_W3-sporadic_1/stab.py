import numpy as np, itertools, json, sys
sys.path.insert(0,'.')
from v import load, check
def norm(v,p):
    v=[int(x)%p for x in v]; i=next(j for j in (2,1,0) if v[j]); inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
def det3(M,p): return int(round(np.linalg.det(np.array(M,dtype=float))))%p
def inv3(M,p):
    M=[[int(x)%p for x in r] for r in M]
    a=np.array(M,dtype=object)
    d=(a[0,0]*(a[1,1]*a[2,2]-a[1,2]*a[2,1])-a[0,1]*(a[1,0]*a[2,2]-a[1,2]*a[2,0])+a[0,2]*(a[1,0]*a[2,1]-a[1,1]*a[2,0]))%p
    if d==0: return None
    adj=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m=[[a[r][c] for c in range(3) if c!=j] for r in range(3) if r!=i]
            adj[j][i]=((-1)**(i+j))*(m[0][0]*m[1][1]-m[0][1]*m[1][0])
    di=pow(int(d),p-2,p); return [[int(x)*di%p for x in r] for r in adj]
def mul(A,B,p): return [[sum(A[i][k]*B[k][j] for k in range(3))%p for j in range(3)] for i in range(3)]
def frame_matrix(P4,p):
    # matrix sending e1,e2,e3,(1,1,1) to P4
    B=[[P4[j][i] for j in range(3)] for i in range(3)]
    Bi=inv3(B,p)
    if Bi is None: return None
    lam=[sum(Bi[i][k]*P4[3][k] for k in range(3))%p for i in range(3)]
    if 0 in lam: return None
    return [[B[i][j]*lam[j]%p for j in range(3)] for i in range(3)]
def stab(S,p):
    S=[norm(x,p) for x in S]; Sset=set(S)
    # find frame in S
    for F in itertools.combinations(S,4):
        A=frame_matrix(F,p)
        if A is not None: break
    Ai=inv3(A,p); cnt=0
    for G in itertools.permutations(S,4):
        B=frame_matrix(G,p)
        if B is None: continue
        T=mul(B,Ai,p)
        if all(norm([sum(T[i][k]*x[k] for k in range(3)) for i in range(3)],p) in Sset for x in S): cnt+=1
    return cnt
if __name__=='__main__':
    for f in sys.argv[1:]:
        p,pts,h=load(f); print(f.split('/')[-1], stab(pts.tolist(),p), flush=True)
