# Enumerate S3 = <g,h> (h involution inverting g) and C3xC3 = <g,g'> (exponent 3) subgroups of PGL(3,q) containing
# a fixed representative g of each class of order-3 cyclic subgroups (cyc.py of the repo), then dedupe by the
# induced partition of points into orbits (equal partitions give identical CNFs up to variable naming).
import sys,json,itertools
sys.path.insert(0,'/home/user/erdos-1159/results/symmetric_q17_19_23')
import cyc, gsat
q=int(sys.argv[1])
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))%q for j in range(3)) for i in range(3))
def scal(A):
    return all(A[i][j]==0 for i in range(3) for j in range(3) if i!=j) and A[0][0]==A[1][1]==A[2][2]!=0
def det(X):
    return (X[0][0]*(X[1][1]*X[2][2]-X[1][2]*X[2][1])-X[0][1]*(X[1][0]*X[2][2]-X[1][2]*X[2][0])+X[0][2]*(X[1][0]*X[2][1]-X[1][1]*X[2][0]))%q
def pnorm(X):
    for r in X:
        for x in r:
            if x:
                inv=pow(x,-1,q); return tuple(tuple(y*inv%q for y in rr) for rr in X)
def nullspace(rows,n):
    # rows: list of length-n vectors mod q; returns basis of nullspace
    M=[list(r) for r in rows]; piv=[]; r=0
    for c in range(n):
        p_=next((i for i in range(r,len(M)) if M[i][c]%q),None)
        if p_ is None: continue
        M[r],M[p_]=M[p_],M[r]; inv=pow(M[r][c],-1,q); M[r]=[x*inv%q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%q:
                f=M[i][c]; M[i]=[(a-f*b)%q for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]; B=[]
    for f in free:
        v=[0]*n; v[f]=1
        for i,c in enumerate(piv): v[c]=(-M[i][f])%q
        B.append(v)
    return B
def solve_conj(A,Bm):
    # all X (projective, invertible) with X A = mu * Bm X for some mu in F_q^*
    out=set()
    for mu in range(1,q):
        rows=[]
        for i in range(3):
            for j in range(3):
                row=[0]*9
                for k in range(3):
                    row[3*i+k]=(row[3*i+k]+A[k][j])%q      # (X A)_ij = sum_k X_ik A_kj
                    row[3*k+j]=(row[3*k+j]-mu*Bm[i][k])%q  # (mu B X)_ij = mu sum_k B_ik X_kj
                rows.append(row)
        N=nullspace(rows,9)
        for coef in itertools.product(range(q),repeat=len(N)):
            if not any(coef): continue
            v=[sum(c*b[t] for c,b in zip(coef,N))%q for t in range(9)]
            X=tuple(tuple(v[3*i:3*i+3]) for i in range(3))
            if det(X): out.add(pnorm(X))
    return out
def inv3(A):  # A^{-1} up to scalar = adjugate
    a=A; adj=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m=[[a[r][c] for c in range(3) if c!=i] for r in range(3) if r!=j]
            adj[i][j]=((-1)**(i+j)*(m[0][0]*m[1][1]-m[0][1]*m[1][0]))%q
    return tuple(map(tuple,adj))
out=[]
for d,t,A in cyc.classes(q):
    if d!=3: continue
    A=tuple(map(tuple,A)); Ai=inv3(A); A2=mm(A,A)
    # S3: involutions h with h A h^-1 = mu A^-1
    H=[X for X in solve_conj(A,Ai) if scal(mm(X,X)) and not scal(X)]
    # C3xC3: g' of order 3 commuting projectively with A (g' A g'^-1 = mu A), g' not in <A>
    G2=[X for X in solve_conj(A,A) if not scal(X) and scal(mm(mm(X,X),X))
        and pnorm(X) not in (pnorm(A),pnorm(A2))]
    print('class',A,'S3-involutions',len(H),'C3xC3 partners',len(G2),file=sys.stderr)
    for kind,L in (('S3',H),('C3xC3',G2)):
        for X in L: out.append((kind,A,X))
# dedupe by orbit partition
seen={}
for kind,A,X in out:
    pp=[gsat.ptperm(A,q),gsat.ptperm(X,q)]
    lab,no=gsat.orbits(pp,q*q+q+1)
    key=tuple(lab)
    if key in seen: continue
    order=gsat.group_order(pp)
    seen[key]=(kind,A,X,order,no)
for kind,A,X,order,no in seen.values():
    print(json.dumps(dict(kind=kind,gens=[A,X],order=order,orbits=no)))
