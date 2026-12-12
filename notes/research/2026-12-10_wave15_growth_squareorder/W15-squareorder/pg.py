# PG(2,Q) with coordinates; collineation permutations; orbit CP-SAT
import itertools, random, time, sys
from ortools.sat.python import cp_model
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
class GF:
    def __init__(s,Q):
        (p,e),=factor(Q).items(); s.p,s.e,s.Q=p,e,Q
        # find primitive poly of degree e over F_p by brute force
        for c in itertools.product(range(p),repeat=e):
            if e>1 and c[0]==0: continue
            # elements as digit tuples; x^e = -sum c_i x^i
            def mulx(v):
                top=v[-1]; w=[0]+list(v[:-1])
                return tuple((w[i]-top*c[i])%p for i in range(e))
            if e==1:
                # find primitive root
                g=None
                for a in range(2,p) if p>2 else [1]:
                    if all(pow(a,(p-1)//r,p)!=1 for r in factor(p-1)) : g=a;break
                pw=[pow(g,k,p) for k in range(p-1)]
                s.exp=[(x,) for x in pw]; break
            cur=(1,)+(0,)*(e-1); seen=set(); pw=[]
            ok=True
            for k in range(Q-1):
                if cur in seen: ok=False;break
                seen.add(cur); pw.append(cur); cur=mulx(cur)
            if ok and cur==(1,)+(0,)*(e-1): s.exp=pw; break
        enc=lambda v: sum(d*p**i for i,d in enumerate(v))
        s.E=[enc(v) for v in s.exp]  # E[k]= int of g^k
        s.L=[None]*Q
        for k,v in enumerate(s.E): s.L[v]=k
        s.add=[[enc(tuple((a//p**i%p + b//p**i%p)%p for i in range(e))) for b in range(Q)] for a in range(Q)]
        s.mul=[[0 if a==0 or b==0 else s.E[(s.L[a]+s.L[b])%(Q-1)] for b in range(Q)] for a in range(Q)]
        s.neg=[next(b for b in range(Q) if s.add[a][b]==0) for a in range(Q)]
        s.inv=[None]+[s.E[(-s.L[a])%(Q-1)] for a in range(1,Q)]
        s.frob=[0]+[s.E[(s.L[a]*p)%(Q-1)] for a in range(1,Q)]
class Plane:
    def __init__(s,Q):
        F=GF(Q); s.F=F; s.Q=Q
        pts=[]
        for a in range(Q):
            for b in range(Q): pts.append((a,b,1))
        for a in range(Q): pts.append((a,1,0))
        pts.append((1,0,0)); s.pts=pts; s.N=len(pts)
        s.idx={v:i for i,v in enumerate(pts)}
        # lines: same normalized triples as dual coords
        s.lines=[]
        for l in pts:
            s.lines.append([i for i,v in enumerate(pts) if s.dot(l,v)==0])
    def dot(s,x,y):
        F=s.F; r=0
        for a,b in zip(x,y): r=F.add[r][F.mul[a][b]]
        return r
    def norm(s,v):
        F=s.F
        for c in (2,1,0):
            if v[c]:
                i=F.inv[v[c]]; return tuple(F.mul[i][x] for x in v)
        raise ValueError
    def perm(s,M,fr=0):
        F=s.F; out=[]
        for v in s.pts:
            w=v
            for _ in range(fr): w=tuple(F.frob[x] for x in w)
            u=tuple(F.mul[M[i][0]][w[0]]^0 if False else 0 for i in range(3))
            u=[]
            for i in range(3):
                r=0
                for j in range(3): r=F.add[r][F.mul[M[i][j]][w[j]]]
                u.append(r)
            out.append(s.idx[s.norm(tuple(u))])
        return out
def orbits(N,gens):
    par=list(range(N))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for g in gens:
        for x in range(N):
            a,b=f(x),f(g[x])
            if a!=b: par[a]=b
    r={}; orb=[0]*N
    for x in range(N): orb[x]=r.setdefault(f(x),len(r))
    return orb,len(r)
def solve(P,orb,no,C,tl=20,minsize=False,workers=1,seed=0,lo=1):
    from collections import Counter
    seen=set(); m=cp_model.CpModel(); X=[m.NewBoolVar('') for _ in range(no)]
    for L in P.lines:
        key=tuple(sorted(orb[x] for x in L))
        if key in seen: continue
        seen.add(key); c=Counter(key)
        e=sum(v*X[o] for o,v in c.items())
        if any(v>C for v in c.values()):
            for o,v in c.items():
                if v>C: m.Add(X[o]==0)
        m.Add(e>=lo); m.Add(e<=C)
    if minsize:
        sz=Counter(orb); m.Minimize(sum(sz[j]*X[j] for j in range(no)))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers; s.parameters.random_seed=seed
    r=s.Solve(m)
    S=None
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): S=[x for x in range(P.N) if s.Value(X[orb[x]])]
    return s.StatusName(r),S
def caps(P,S):
    Ss=set(S); return [sum(1 for x in L if x in Ss) for L in P.lines]
