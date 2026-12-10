# Smith normal form invariants of incidence matrix of PG(2,p) over Z (own elimination)
import sys
from plane import pg2
def snf_invariants(M):
    M=[row[:] for row in M]; m=len(M); n=len(M[0]); inv=[]
    r=0
    for c in range(n):
        if r>=m: break
        # find pivot with minimal nonzero abs in submatrix
        while True:
            piv=None
            for i in range(r,m):
                for j in range(r,n):
                    if M[i][j] and (piv is None or abs(M[i][j])<abs(M[piv[0]][piv[1]])):
                        piv=(i,j)
                        if abs(M[i][j])==1: break
                if piv and abs(M[piv[0]][piv[1]])==1: break
            if piv is None: return inv
            i,j=piv
            M[r],M[i]=M[i],M[r]
            for row in M: row[r],row[j]=row[j],row[r]
            a=M[r][r]; done=True
            for i in range(r+1,m):
                if M[i][r]:
                    q=M[i][r]//a
                    if q: M[i]=[x-q*y for x,y in zip(M[i],M[r])]
                    if M[i][r]: done=False
            for j in range(r+1,n):
                if M[r][j]:
                    q=M[r][j]//a
                    if q:
                        for row in M: row[j]-=q*row[r]
                    if M[r][j]: done=False
            if done:
                # ensure divisibility: if a doesn't divide some entry, add row
                bad=None
                for i in range(r+1,m):
                    for j in range(r+1,n):
                        if M[i][j]%a: bad=i;break
                    if bad is not None: break
                if bad is None:
                    inv.append(abs(a)); r+=1; break
                M[r]=[x+y for x,y in zip(M[r],M[bad])]
    return inv
for p in map(int,sys.argv[1:]):
    pts,idx,lines=pg2(p); n=len(pts)
    A=[[0]*n for _ in range(n)]
    for L,l in enumerate(lines):
        for x in l: A[L][x]=1
    inv=snf_invariants(A)
    from collections import Counter
    print(p, n, sorted(Counter(inv).items()), "expected: 1^%d, p^%d, p(p+1)^1"%((p*p+p+2)//2,(p*p+p)//2-1))
