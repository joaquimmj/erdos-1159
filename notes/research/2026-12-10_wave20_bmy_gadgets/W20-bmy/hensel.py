# Iterated lifting of the collinearity structure of S subset PG(2,p) to Z/p^K (K up to kmax).
import json,sys,numpy as np
from tool import plane, det
def solve_mod(A,b,p):
    A=A%p; b=b%p; rows,cols=A.shape; M=np.hstack([A,b.reshape(-1,1)]).astype(np.int64); r=0; piv=[]
    for c in range(cols):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        k=r+nz[0]; M[[r,k]]=M[[k,r]]
        M[r]=(M[r]*pow(int(M[r,c]),p-2,p))%p
        col=M[:,c].copy(); col[r]=0; nzr=np.nonzero(col)[0]
        if len(nzr): M[nzr]=(M[nzr]-np.outer(col[nzr],M[r]))%p
        piv.append(c); r+=1
        if r==rows: break
    if np.any(M[r:,cols]%p): return None
    x=np.zeros(cols,dtype=np.int64)
    for i,c in enumerate(piv): x[c]=M[i,cols]
    return x
def hensel(p,S,kmax=6):
    P,I,L=plane(p); S=sorted(S); n=len(S); pos={s:i for i,s in enumerate(S)}; Sset=set(S)
    trip=[]
    for l in range(len(P)):
        on=[x for x in L[l] if x in Sset]
        for j in range(2,len(on)): trip.append((pos[on[0]],pos[on[1]],pos[on[j]]))
    V=[list(P[s]) for s in S]  # python ints, exact
    # Jacobian mod p
    A=np.zeros((len(trip),3*n),dtype=np.int64)
    for r,(i,j,k) in enumerate(trip):
        vs=[V[i],V[j],V[k]]
        for w,idx in enumerate((i,j,k)):
            for c in range(3):
                e=[0,0,0]; e[c]=1; args=list(vs); args[w]=e
                A[r,3*idx+c]+=det(*args)
    A%=p
    for k in range(1,kmax+1):
        pk=p**k
        d=[det(V[i],V[j],V[k3]) for (i,j,k3) in trip]
        assert all(x%pk==0 for x in d)
        b=np.array([(-(x//pk))%p for x in d],dtype=np.int64)
        x=solve_mod(A,b,p)
        if x is None: return k  # lifts to Z/p^k but not Z/p^{k+1}
        for i in range(n):
            for c in range(3): V[i][c]+=pk*int(x[3*i+c])
    return kmax+1
if __name__=='__main__':
    p=int(sys.argv[1])
    for fn in sys.argv[2:]:
        for S in json.load(open(fn)):
            from tool import profile
            ld,t=profile(p,S)
            if max(ld)>5: continue
            K=hensel(p,S)
            if K>=2: print(fn.split('/')[-1],'n',len(S),'t',dict(sorted(t.items())),'lifts to Z/p^%d'%K,flush=True)
