import sys,json,random
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
def allpts(p): return [(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
def nullvec(M,p):
    M=[r[:] for r in M]; n=len(M[0]); piv=[]; r=0
    for c in range(n):
        k=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r]; iv=pow(M[r][c],p-2,p); M[r]=[x*iv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]
    if len(free)!=1: return None
    f=free[0]; v=[0]*n; v[f]=1
    for i,c in enumerate(piv): v[c]=(-M[i][f])%p
    return v
def mon(P): x,y,z=P; return [x*x,y*y,z*z,x*y,x*z,y*z]
def best_conic(p,B,samples,rng):
    best=0
    Bm=[mon(P) for P in B]
    for _ in range(samples):
        S=rng.sample(range(len(B)),5)
        v=nullvec([Bm[i][:] for i in S],p)
        if v is None: continue
        a,b,c,d,e,f=v  # ax^2+by^2+cz^2+dxy+exz+fyz ; matrix det*8: 
        # irreducible iff det of symmetric matrix [[2a,d,e],[d,2b,f],[e,f,2c]] != 0 (p odd)
        M=[[2*a,d,e],[d,2*b,f],[e,f,2*c]]
        det=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))%p
        if det==0: continue
        cnt=sum(1 for m in Bm if sum(x*y for x,y in zip(m,v))%p==0)
        best=max(best,cnt)
    return best
if __name__=="__main__":
    p=int(sys.argv[1]); pts=json.load(open(sys.argv[2]))
    pts=pts["points"] if isinstance(pts,dict) else pts
    A=allpts(p); B=[A[i] for i in pts]; rng=random.Random(1); ns=int(sys.argv[3])
    b=best_conic(p,B,ns,rng)
    rb=[best_conic(p,rng.sample(A,len(B)),ns,rng) for _ in range(3)]
    print(f"p={p} |B|={len(B)} best conic count={b}  random sets same size: {rb}")
