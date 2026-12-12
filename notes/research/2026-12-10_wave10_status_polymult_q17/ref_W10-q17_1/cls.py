import sys, itertools, collections
q=int(sys.argv[1])
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))%q for j in range(3)) for i in range(3))
I=((1,0,0),(0,1,0),(0,0,1))
def isscal(A): return all(A[i][j]==0 for i in range(3) for j in range(3) if i!=j) and A[0][0]==A[1][1]==A[2][2]
def order(A):
    B=A;n=1
    while not isscal(B):
        B=mm(B,A);n+=1
        if n>10**5: raise Exception
    return n
# polys as tuples coeff low->high, monic
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
    return tuple(r)
def roots(p): return [x for x in range(q) if sum(c*pow(x,i,q) for i,c in enumerate(p))%q==0]
irr={1:[(a,1) for a in range(1,q)]}
irr[2]=[(a,b,1) for a in range(1,q) for b in range(q) if not roots((a,b,1))]
irr[3]=[(a,b,c,1) for a in range(1,q) for b in range(q) for c in range(q) if not roots((a,b,c,1))]
def comp(p):
    d=len(p)-1; M=[[0]*d for _ in range(d)]
    for i in range(1,d): M[i][i-1]=1
    for i in range(d): M[i][d-1]=(-p[i])%q
    return M
def bd(blocks):
    M=[[0]*3 for _ in range(3)];o=0
    for B in blocks:
        d=len(B)
        for i in range(d):
            for j in range(d): M[o+i][o+j]=B[i][j]
        o+=d
    return tuple(map(tuple,M))
# elementary divisor multisets
eds=[]
for p in irr[3]: eds.append([p])
for p in irr[2]:
    for l in irr[1]: eds.append([p,l])
L=irr[1]
for l in L: eds.append([pmul(pmul(l,l),l)]); eds.append([pmul(l,l),l]); eds.append([l,l,l])
for l in L:
    for m in L:
        if m!=l: eds.append([pmul(l,l),m]); eds.append([l,l,m])
for a,b,c in itertools.combinations(L,3): eds.append([a,b,c])
reps=[bd([comp(p) for p in e]) for e in eds]
# invariant: (charpoly, minpoly) -> compute via linear algebra: easier use canonical key = sorted elementary divisors; for powers use char+min computed numerically
def charpoly(A):
    a=A; tr=(a[0][0]+a[1][1]+a[2][2])%q
    m2=(a[0][0]*a[1][1]-a[0][1]*a[1][0]+a[0][0]*a[2][2]-a[0][2]*a[2][0]+a[1][1]*a[2][2]-a[1][2]*a[2][1])%q
    det=(a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))%q
    return ((-det)%q,m2,(-tr)%q,1)
def minpolydeg(A):
    # degree of minimal polynomial: check if I,A linearly dependent etc
    def flat(M): return [x for r in M for x in r]
    vs=[flat(I),flat(A),flat(mm(A,A))]
    def rank(rows):
        rows=[r[:] for r in rows];rk=0
        for c in range(9):
            piv=None
            for r in range(rk,len(rows)):
                if rows[r][c]%q: piv=r;break
            if piv is None: continue
            rows[rk],rows[piv]=rows[piv],rows[rk]
            inv=pow(rows[rk][c],q-2,q)
            rows[rk]=[x*inv%q for x in rows[rk]]
            for r in range(len(rows)):
                if r!=rk and rows[r][c]: f=rows[r][c];rows[r]=[(x-f*y)%q for x,y in zip(rows[r],rows[rk])]
            rk+=1
        return rk
    if rank(vs[:2])==1: return 1
    if rank(vs)==2: return 2
    return 3
def key(A): return (charpoly(A),minpolydeg(A))  # for 3x3 char + deg(min) suffices
def pkey(A):
    return min(key(tuple(tuple(x*mu%q for x in r) for r in A)) for mu in range(1,q))
cls={}
for R in reps:
    k=pkey(R)
    if k not in cls: cls[k]=R
print('proj classes',len(cls))
seen=set();sub=collections.Counter()
for k,R in cls.items():
    if k in seen: continue
    n=order(R)
    P=R; gens=[]
    pw={1:R}
    B=R
    for e in range(2,n):
        B=mm(B,R)
        if __import__('math').gcd(e,n)==1: seen.add(pkey(B))
    seen.add(k)
    sub[n]+=1
print(sorted(sub.items()))
