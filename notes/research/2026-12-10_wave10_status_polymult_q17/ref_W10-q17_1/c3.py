import sys,itertools
q=int(sys.argv[1])
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))%q for j in range(3)) for i in range(3))
def det(a): return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))%q
def isscal(A): return all(A[i][j]==0 for i in range(3) for j in range(3) if i!=j) and A[0][0]==A[1][1]==A[2][2]
def norm(A):
    f=[x for r in A for x in r]; i=next(k for k,x in enumerate(f) if x); inv=pow(f[i],q-2,q)
    return tuple(tuple(x*inv%q for x in r) for r in A)
def nullspace(M):  # M rows x 9
    M=[r[:] for r in M];piv=[];rk=0
    for c in range(9):
        p=next((r for r in range(rk,len(M)) if M[r][c]),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk];inv=pow(M[rk][c],q-2,q);M[rk]=[x*inv%q for x in M[rk]]
        for r in range(len(M)):
            if r!=rk and M[r][c]: f=M[r][c];M[r]=[(x-f*y)%q for x,y in zip(M[r],M[rk])]
        piv.append(c);rk+=1
    free=[c for c in range(9) if c not in piv];basis=[]
    for fc in free:
        v=[0]*9;v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-M[i][fc])%q
        basis.append(v)
    return basis
def partners(g):
    G=set();cur=g
    for _ in range(3): G.add(norm(cur));cur=mm(cur,g)
    out=set();invols=set()
    gi=mm(g,g)
    for mu in range(1,q):
        for target,kind in ((g,'c'),(gi,'i')):
            # X g = mu target X
            rows=[]
            for i in range(3):
                for j in range(3):
                    r=[0]*9
                    for k in range(3):
                        r[i*3+k]=(r[i*3+k]+g[k][j])%q     # X[i][k] g[k][j]
                        r[k*3+j]=(r[k*3+j]-mu*target[i][k])%q
                    rows.append(r)
            B=nullspace(rows)
            for co in itertools.product(range(q),repeat=len(B)):
                if not any(co): continue
                v=[sum(c*b[t] for c,b in zip(co,B))%q for t in range(9)]
                X=(tuple(v[0:3]),tuple(v[3:6]),tuple(v[6:9]))
                if det(X)==0: continue
                X=norm(X)
                if kind=='c':
                    if isscal(mm(mm(X,X),X)) and X not in G: out.add(X)
                else:
                    if isscal(mm(X,X)) and not isscal(X): invols.add(X)
    return len(out),len(invols)
w=[x for x in range(2,q) if pow(x,3,q)==1]
reps=[]
if w:
    o=w[0]
    reps.append(('diag11w',((1,0,0),(0,1,0),(0,0,o))))
    reps.append(('diag1ww2',((1,0,0),(0,o,0),(0,0,o*o%q))))
    c=next(x for x in range(2,q) if all(pow(y,3,q)!=x for y in range(q)))
    reps.append(('comp x3-c',((0,0,c),(1,0,0),(0,1,0))))
else:
    reps.append(('1+comp(x2+x+1)',((1,0,0),(0,0,q-1),(0,1,q-1))))
for n,g in reps: print(n,partners(g))
