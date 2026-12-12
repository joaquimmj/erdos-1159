#!/usr/bin/env python3
"""Structured CNF for v=3q+1 (q=p prime, q=1 mod 4): S (0,1,4)-set of size 3q+1 together with the
forced set H (|H|=q(q-9)/4) of external points on no tangent. Implied constraints (Prop. 3q+1 in notes):
block -> |L cap H|=(q-9)/4 ; tangent -> |L cap H|=0 ; zero-line -> |L cap H|=(q+3)/4.
Symmetry breaking as gen014.py. usage: gen3q1.py p lam out.cnf"""
import sys, itertools
from pysat.card import CardEnc, EncType
from gen014 import build, jinv, crossratio
p=int(sys.argv[1]); lam=int(sys.argv[2]); out=sys.argv[3]
q=p; v=3*q+1; hs=q*(q-9)//4; mb=(q-9)//4; mz=(q+3)//4
P,idx,Lines,Lc,norm=build(p); N=len(P)
x=lambda i:i+1; h=lambda i:N+i+1; nv=2*N; cls=[]
def card(lits,k,kind,guard=None):
    global nv
    f={'eq':CardEnc.equals,'le':CardEnc.atmost,'ge':CardEnc.atleast}[kind]
    e=f(lits,bound=k,top_id=nv,encoding=EncType.totalizer); nv=max(nv,e.nv)
    for c in e.clauses: cls.append(([-guard] if guard else [])+c)
j0=jinv(lam,p)
for f in [(1,0,0),(0,1,0),(1,1,0),(1,lam,0),(0,0,1),(1,0,1)]: cls.append([x(idx[norm(f)])])
for i in range(N): cls.append([-x(i),-h(i)])
OL=[];BL=[];TL=[]
for L,n in zip(Lines,Lc):
    xs=[x(i) for i in L]; hs_=[h(i) for i in L]
    for c in itertools.combinations(xs,5): cls.append([-a for a in c])
    for a,b in itertools.combinations(range(len(xs)),2):
        cls.append([-xs[a],-xs[b]]+[xs[t] for t in range(len(xs)) if t not in (a,b)])
    for a,b,c in itertools.combinations(range(len(xs)),3):
        cls.append([-xs[a],-xs[b],-xs[c]]+[xs[t] for t in range(len(xs)) if t not in (a,b,c)])
    for quad in itertools.combinations(L,4):
        if jinv(crossratio(*[P[i] for i in quad],n,p),p)<j0: cls.append([-x(i) for i in quad])
    nv+=1; o=nv; nv+=1; b=nv   # o: zero line, b: block
    OL.append(o); BL.append(b); nv+=1; tg=nv; TL.append(tg)
    cls.append([o,b,tg]); cls.append([-tg,-o]); cls.append([-tg,-b]); cls.append([-o,-b])
    for a_ in xs: cls.append([-o,-a_])
    cls.append([o]+xs)
    for a_,b_ in itertools.combinations(xs,2): cls.append([-a_,-b_,b])
    for i in range(len(xs)): cls.append([-b]+[xs[t] for t in range(len(xs)) if t!=i])
    # tangent (not o, not b): no H points
    for hh in hs_: cls.append([o,b,-hh])
    card(hs_,mb,'eq',b); card(hs_,mz,'eq',o)
for Pi in range(N):
    thr=[k for k,L in enumerate(Lines) if Pi in L]
    nv+=1; lp=nv  # lp: L-point (external, not H)
    cls.append([x(Pi),h(Pi),lp]); cls.append([-lp,-x(Pi)]); cls.append([-lp,-h(Pi)])
    card([BL[k] for k in thr],q,'eq',x(Pi)); card([TL[k] for k in thr],1,'eq',x(Pi))
    card([TL[k] for k in thr],0,'le',h(Pi)) if False else [cls.append([-h(Pi),-TL[k]]) for k in thr]
    card([OL[k] for k in thr],mz,'eq',h(Pi)); card([BL[k] for k in thr],(3*q+1)//4,'eq',h(Pi))
    card([TL[k] for k in thr],4,'eq',lp); card([OL[k] for k in thr],mb,'eq',lp); card([BL[k] for k in thr],3*(q-1)//4,'eq',lp)
card([x(i) for i in range(N)],v,'eq'); card([h(i) for i in range(N)],hs,'eq')
with open(out,'w') as f:
    f.write("p cnf %d %d\n"%(nv,len(cls)))
    for c in cls: f.write(" ".join(map(str,c))+" 0\n")
print(p,lam,nv,len(cls),file=sys.stderr)
