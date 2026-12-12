import itertools, math, sys
def plane(q):
    pts=[]
    for a in range(q):
        for b in range(q): pts.append((a,b,1))
    for a in range(q): pts.append((a,1,0))
    pts.append((1,0,0))
    idx={p:i for i,p in enumerate(pts)}
    lines=[]
    for L in pts:  # dual coords
        lines.append([i for i,P in enumerate(pts) if (L[0]*P[0]+L[1]*P[1]+L[2]*P[2])%q==0])
    return pts,idx,lines
def norm(p,q):
    p=[x%q for x in p]
    for i in (2,1,0):
        if p[i]:
            inv=pow(p[i],q-2,q); return tuple((x*inv)%q for x in p)
def load(fn,q):
    S=[]
    for ln in open(fn):
        ln=ln.strip()
        if not ln or ln.startswith('#'): continue
        S.append(norm(list(map(int,ln.split()[:3])),q))
    return S
def analyze(fn,q):
    pts,idx,lines=plane(q); N=len(pts)
    S=set(idx[p] for p in load(fn,q)); s=len(S)
    n=[sum(1 for P in L if P in S) for L in lines]
    C=max(n); assert min(n)>=1
    # (1) primal two-valued
    best=-10**18
    for b in range(0,q+3):
        for c in range(-b,3*q):
            R=N*b*(b+1)+s*c*(2*b+c+1)
            V=sorted((b*(q+1)+c*x for x in n),reverse=True)
            for D in range(1,N+1):
                if V[D-1]<D: break
            # largest D with V[D-1]>=D is D-1 at break
            Dm=D-1
            if Dm>=1: best=max(best,Dm*(Dm+1)-R)
    # (2) dual nonlinear f
    bestd=(-10**18,None)
    ptl=[[] for _ in range(N)]
    for li,L in enumerate(lines):
        for P in L: ptl[P].append(li)
    for f in itertools.product(range(0,5),repeat=C):
        if not any(f): continue
        fl=[f[x-1] for x in n]
        R=sum(v*(v+1) for v in fl)
        V=sorted((sum(fl[l] for l in ptl[P]) for P in range(N)),reverse=True)
        Dm=0
        for D in range(1,N+1):
            if V[D-1]>=D: Dm=D
            else: break
        if Dm>=1 and Dm*(Dm+1)-R>bestd[0]: bestd=(Dm*(Dm+1)-R,f,Dm,R)
    print(fn.split('/')[-1],"q",q,"s",s,"C",C,"primal best margin",best,"dual best",bestd,flush=True)
base='/home/user/erdos-1159/results/'
for fn,q in [('q7_cap4.txt',7),('q11_cap4.txt',11),('q13_cap5.txt',13)]:
    analyze(base+fn,q)
