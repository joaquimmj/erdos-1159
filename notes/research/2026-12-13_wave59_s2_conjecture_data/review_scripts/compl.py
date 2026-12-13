# Independent test of Lemma 2(d): 7 points with rank-7 system -> how many consistent 8th points (full-support d=1)?
import numpy as np, itertools, sys
p=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2]))
eps=list(itertools.product([0,1],repeat=3))
def row(P,e):
    # P=(x,y,z) homogeneous; lines z=(m,b): y=mx+b  <=> point on line: y*? ; affine (X,Y): X*m + b = Y ; inf (1:Y:0): m = Y
    x,y,zz=P; one=[1,*e]
    if zz==1: xi=(x,1); Y=y
    else: xi=(1,0); Y=y
    return [xi[0]*c for c in one]+[xi[1]*c for c in one], Y
def solve_rank(M,b):
    M=[list(r)+[bb] for r,bb in zip(M,b)]; n=len(M); c=8; r=0; piv=[]
    for col in range(c):
        pr=next((i for i in range(r,n) if M[i][col]%p),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; iv=pow(M[r][col],p-2,p); M[r]=[(v*iv)%p for v in M[r]]
        for i in range(n):
            if i!=r and M[i][col]%p:
                f=M[i][col]; M[i]=[(a-f*b2)%p for a,b2 in zip(M[i],M[r])]
        piv.append(col); r+=1
    cons=all(M[i][c]%p==0 for i in range(r,n))
    return r,cons
def leftkernel_fullsupport(M):
    # d and whether unique left-kernel vector has full support (d==1)
    A=np.array(M).T.tolist()  # 8x8 transpose; kernel of A = left kernel of M
    # nullspace mod p
    Mx=[r[:] for r in A]; n=8; piv=[]; r=0
    for col in range(n):
        pr=next((i for i in range(r,n) if Mx[i][col]%p),None)
        if pr is None: continue
        Mx[r],Mx[pr]=Mx[pr],Mx[r]; iv=pow(Mx[r][col],p-2,p); Mx[r]=[(v*iv)%p for v in Mx[r]]
        for i in range(n):
            if i!=r and Mx[i][col]%p:
                f=Mx[i][col]; Mx[i]=[(a-f*b2)%p for a,b2 in zip(Mx[i],Mx[r])]
        piv.append(col); r+=1
    free=[j for j in range(n) if j not in piv]
    if len(free)!=1: return len(free),False
    v=[0]*n; v[free[0]]=1
    for i,pc in enumerate(piv): v[pc]=(-Mx[i][free[0]])%p
    return 1,all(x%p for x in v)
allP=[(x,y,1) for x in range(p) for y in range(p)]+[(1,y,0) for y in range(p)]
hist={}
for t in range(int(sys.argv[3])):
    mode=t%2
    if mode==0:  # quadratic-map configuration: two random cubes of lines
        while True:
            q1=rng.integers(0,p,(4,2)); q2=rng.integers(0,p,(4,2)); pts=[]
            ok=True
            for e in eps:
                v=np.array([1,*e]); m1,b1=v@q1%p; m2,b2=v@q2%p
                if m1==m2: ok=False;break
                X=(b2-b1)*pow(int(m1-m2),p-2,p)%p; pts.append((int(X),int((m1*X+b1)%p),1))
            if ok: break
        pts7=pts[:7]
    else:
        pts7=[allP[i] for i in rng.choice(len(allP),7)]
    rows=[row(P,e) for P,e in zip(pts7,eps[:7])]
    r7,_=solve_rank([a for a,_ in rows],[b for _,b in rows])
    if r7<7: hist.setdefault(('r7<7',mode),0); hist[('r7<7',mode)]+=1; continue
    good=0
    for P8 in allP:
        rows8=rows+[row(P8,eps[7])]
        M=[a for a,_ in rows8]; Y=[b for _,b in rows8]
        d,fs=leftkernel_fullsupport(M)
        if d==1 and fs:
            rk,cons=solve_rank(M,Y)
            if cons: good+=1
    key=(good,mode); hist[key]=hist.get(key,0)+1
print(p,hist)
