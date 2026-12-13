# Independent reviewer code: B0 enumeration (SAT, pysat) + G-orbits + elation test.
import sys, itertools, numpy as np
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
q=int(sys.argv[1]); C=4
# field: prime, or q=9 as F3[t]/(t^2 - t - 1)
if q==9:
    els=[(a,b) for a in range(3) for b in range(3)]
    def mulp(u,v):
        a,b=u;c,d=v  # (a+bt)(c+dt)= ac + (ad+bc)t + bd t^2 ; t^2=t+1
        return ((a*c+b*d)%3, (a*d+b*c+b*d)%3)
    idx={e:i for i,e in enumerate(els)}
    ADD=[[idx[((els[i][0]+els[j][0])%3,(els[i][1]+els[j][1])%3)] for j in range(q)] for i in range(q)]
    MUL=[[idx[mulp(els[i],els[j])] for j in range(q)] for i in range(q)]
    p=3
else:
    ADD=[[(i+j)%q for j in range(q)] for i in range(q)]; MUL=[[(i*j)%q for j in range(q)] for i in range(q)]; p=q
ZERO=[i for i in range(q) if all(ADD[i][j]==j for j in range(q))][0]
ONE=[i for i in range(q) if all(MUL[i][j]==j for j in range(q))][0]
NEG=[[j for j in range(q) if ADD[i][j]==ZERO][0] for i in range(q)]
INV=[None if i==ZERO else [j for j in range(q) if MUL[i][j]==ONE][0] for i in range(q)]
def pw(a,e):
    r=ONE
    for _ in range(e): r=MUL[r][a]
    return r
frobs=[list(range(q))] + ([[pw(a,3) for a in range(q)]] if q==9 else [])
pv=lambda x,y:1+x*q+y; sv=lambda m:1+q*q+m
def enum(fixed):
    pool=IDPool(start_from=q*q+q+1); cls=[]
    for m in range(q):
        for b in range(q):
            lits=[pv(x,ADD[MUL[m][x]][b]) for x in range(q)]+[sv(m)]
            cls.append(lits); cls+=CardEnc.atmost(lits,C,vpool=pool,encoding=EncType.totalizer).clauses
    for x in range(q):
        col=[pv(x,y) for y in range(q)]
        cls+=CardEnc.equals(col,2,vpool=pool,encoding=EncType.totalizer).clauses
    linf=[sv(m) for m in range(q)]
    cls.append(linf); cls+=CardEnc.atmost(linf,C,vpool=pool,encoding=EncType.totalizer).clauses
    for x,ys in fixed:
        for y in range(q): cls.append([pv(x,y)] if y in ys else [-pv(x,y)])
    s=Solver(name='cd15',bootstrap_with=cls); out=[]
    nv=q*q+q
    while s.solve():
        m=s.get_model(); S=tuple(v-1 for v in m[:nv] if v>0)
        out.append(S); s.add_clause([-(v) for v in m[:nv] if v>0]+[v for v in range(1,nv+1) if m[v-1]<0])
    return out
# group G
perms=[]
for f in frobs:
  for a in range(q):
    if a==ZERO: continue
    for b in range(q):
      if b==ZERO: continue
      for c in range(q):
        for d in range(q):
          for mm in range(q):
            P=[0]*(q*q+q)
            for x in range(q):
              for y in range(q):
                xf,yf=f[x],f[y]
                P[x*q+y]=ADD[MUL[a][xf]][c]*q+ADD[ADD[MUL[b][yf]][MUL[mm][xf]]][d]
            for M in range(q):
              P[q*q+M]=q*q+MUL[ADD[MUL[b][f[M]]][mm]][INV[a]]
            perms.append(P)
perms=np.array(perms,dtype=np.int16); print("|G|=",len(perms))
def canon(S):
    im=np.sort(perms[:,list(S)],axis=1)
    o=np.lexsort(im.T[::-1]); mn=tuple(im[o[0]])
    stab=int(np.all(im==np.array(sorted(S)),axis=1).sum())
    return mn,stab
# elations with axis through R=(0:1:0): projective points as vectors; S as projective points
def proj(S):
    pts=[]
    for t in S:
        if t<q*q: x,y=divmod(t,q); pts.append((x,y,ONE))
        else: pts.append((ONE,t-q*q,ZERO))
    return pts
def norm(v):
    for c in v:
        if c!=ZERO:
            i=INV[c]; return tuple(MUL[i][u] for u in v)
allpts=sorted({norm((a,b,c)) for a in range(q) for b in range(q) for c in range(q) if (a,b,c)!=(ZERO,)*3})
def dot(u,v):
    r=ZERO
    for a,b in zip(u,v): r=ADD[r][MUL[a][b]]
    return r
R=(ZERO,ONE,ZERO)
lines=allpts  # dual coords
def elations():
    # u(P) = P + (lambda . P) Z  with lambda the axis (dual), Z centre on axis, as linear map
    res=[]
    for L in lines:
        if dot(L,R)!=ZERO: continue
        for Z in allpts:
            if dot(L,Z)!=ZERO: continue
            for t in range(q):
                if t==ZERO: continue
                res.append((L,Z,t))
    return res
ELS=elations(); print("elations with axis through R:",len(ELS))
def apply_el(e,P):
    L,Z,t=e; s=MUL[t][dot(L,P)]
    return norm(tuple(ADD[P[i]][MUL[s][Z[i]]] for i in range(3)))
def el_sym(S):
    PS=set(norm(v) for v in proj(S)); n=0
    for e in ELS:
        if all(apply_el(e,P) in PS for P in PS): n+=1
    return n
fixed0=(0,[ZERO,ONE])
models=[]; br={}
for v in range(q):
    if v==ZERO: continue
    ms=enum([fixed0,(1,[ZERO,v])]); br[v]=len(ms); models+=ms
print("branch counts",sorted(br.values()),"total",len(models), "v=ONE:",br[ONE],"v=-1:",br[NEG[ONE]])
orb={}
for S in models:
    cf,st=canon(S)
    orb.setdefault(cf,[S,st,0]); orb[cf][2]+=1
print("orbits:",len(orb))
for cf,(S,st,n) in orb.items():
    k=sum(1 for t in S if t>=q*q)
    inv1=any(canon(T)[0]==cf for T in models if len(T)==len(S) and T[:4]==(0*q+ZERO,0*q+ONE) or False) 
    print("size",len(S),"k",k,"stab",st,"orbit",len(perms)//st,"normalized-models",n,"elation-syms",el_sym(S))
