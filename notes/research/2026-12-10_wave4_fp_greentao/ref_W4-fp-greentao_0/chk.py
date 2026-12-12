import itertools,sys
p=11
P=[tuple(map(int,l.split())) for l in open(sys.argv[1]).read().split('\n')[1:] if l.strip()]
def det(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%p
from collections import Counter
# lines through pairs
lines={}
for i,j in itertools.combinations(range(len(P)),2):
    S=frozenset(k for k in range(len(P)) if det(P[i],P[j],P[k])==0)
    lines[S]=1
print(len(P),Counter(len(s) for s in lines))
# max points on cubic: rank of monomial matrix over subsets via greedy: compute for each 9-subset nullspace... instead compute kernel dim of all 19 (rank)
mons=[(a,b,3-a-b) for a in range(4) for b in range(4-a)]
def row(x): return [pow(x[0],e[0],p)*pow(x[1],e[1],p)*pow(x[2],e[2],p)%p for e in mons]
def rank(M):
    M=[r[:] for r in M];r=0
    for c in range(10):
        piv=next((i for i in range(r,len(M)) if M[i][c]),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r];inv=pow(M[r][c],p-2,p)
        M[r]=[v*inv%p for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c];M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
# exact max on cubic: for each 9-subset of rank 9, kernel cubic, count zeros
import random
best=0
rows=[row(x) for x in P]
def kernel(M):
    # return basis of nullspace
    M=[r[:] for r in M];piv=[];r=0
    for c in range(10):
        pv=next((i for i in range(r,len(M)) if M[i][c]),None)
        if pv is None: continue
        M[r],M[pv]=M[pv],M[r];inv=pow(M[r][c],p-2,p);M[r]=[v*inv%p for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c];M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        piv.append(c);r+=1
    free=[c for c in range(10) if c not in piv];B=[]
    for f in free:
        v=[0]*10;v[f]=1
        for i,c in enumerate(piv): v[c]=(-M[i][f])%p
        B.append(v)
    return B
cnt=0
for S in itertools.combinations(range(len(P)),9):
    K=kernel([rows[i] for i in S])
    if len(K)==1:
        v=K[0]
        z=sum(1 for rw in rows if sum(a*b for a,b in zip(rw,v))%p==0)
        best=max(best,z)
    else:
        # pencil: enumerate combos
        for coeffs in itertools.product(range(p),repeat=len(K)):
            if not any(coeffs): continue
            v=[sum(c*k[t] for c,k in zip(coeffs,K))%p for t in range(10)]
            z=sum(1 for rw in rows if sum(a*b for a,b in zip(rw,v))%p==0)
            best=max(best,z)
print("max on cubic",best)
