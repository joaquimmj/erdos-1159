# SAT generator for blocking sets with caps; diversity via random exclusions
import sys, random, json, time, argparse
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from fol import Field, pg
ap=argparse.ArgumentParser()
ap.add_argument('q',type=int); ap.add_argument('cap',type=int)
ap.add_argument('--smin',type=int,default=0); ap.add_argument('--smax',type=int,default=10**9)
ap.add_argument('--n',type=int,default=50); ap.add_argument('--k5',type=int,default=-1,help='max # lines with load == cap (others <= cap-1)')
ap.add_argument('--k5min',type=int,default=0); ap.add_argument('--minimal',type=int,default=1)
ap.add_argument('--excl',type=float,default=0.2); ap.add_argument('--seed',type=int,default=1)
ap.add_argument('--group',default='');ap.add_argument('--tlim',type=float,default=300); ap.add_argument('--out',required=True)
a=ap.parse_args()
random.seed(a.seed)
F=Field(a.q); pts,idx,lines=pg(F); N=len(pts)
cnf=CNF(); top=N
if a.group:
    import numpy as np
    def app(M,v):
        w=[0,0,0]
        for r in range(3):
            acc=0
            for c in range(3): acc=int(F.ADD[acc,F.MUL[M[r][c],v[c]]])
            w[r]=acc
        from fol import normalize_pt
        return idx[normalize_pt(F,w)]
    gens=[]
    for g in a.group.split(','):
        if g=='cyc': gens.append([[0,1,0],[0,0,1],[1,0,0]])
        elif g=='swap': gens.append([[0,1,0],[1,0,0],[0,0,1]])
        elif g.startswith('diag'):
            a1,a2=map(int,g[4:].split('_')); gens.append([[1,0,0],[0,a1,0],[0,0,a2]])
        elif g.startswith('rnd'):
            import random as R; R.seed(int(g[3:]))
            while True:
                M=[[R.randrange(F.q) for _ in range(3)] for _ in range(3)]
                from fol import det3
                if det3(F,M): break
            gens.append(M)
    perms=[[app(M,pts[i]) for i in range(N)] for M in gens]
    for P in perms:
        for i in range(N): cnf.append([-(i+1),P[i]+1]); cnf.append([(i+1),-(P[i]+1)])
for L in lines:
    lits=[i+1 for i in L]; cnf.append(lits)
if a.k5<0:
    for L in lines:
        e=CardEnc.atmost([i+1 for i in L],bound=a.cap,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
else:
    evars=[]
    for L in lines:
        top+=1; ev=top; evars.append(ev)
        e=CardEnc.atmost([i+1 for i in L],bound=a.cap,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
        e=CardEnc.atmost([i+1 for i in L]+[-ev],bound=a.cap,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    e=CardEnc.atmost(evars,bound=a.k5,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    if a.k5min>0:
        e=CardEnc.atleast(evars,bound=a.k5min,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
if a.minimal:
    ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(N)]
    for i in range(N):
        ts=[]
        for li in ptl[i]:
            top+=1; t=top; ts.append(t)
            for j in lines[li]:
                if j!=i: cnf.append([-t,-(j+1)])
            cnf.append([-t,i+1])
        cnf.append([-(i+1)]+ts)
xs=list(range(1,N+1))
if a.smax<N:
    e=CardEnc.atmost(xs,bound=a.smax,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
if a.smin>0:
    e=CardEnc.atleast(xs,bound=a.smin,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
s=Cadical153(bootstrap_with=cnf.clauses)
sols=[]; t0=time.time(); fails=0
while len(sols)<a.n and time.time()-t0<a.tlim:
    ex=[-(i+1) for i in random.sample(range(N),int(a.excl*N))]
    if s.solve(assumptions=ex):
        m=s.get_model(); S=[i for i in range(N) if m[i]>0]
        sols.append(S); s.add_clause([-(i+1) for i in S]); json.dump(sols,open(a.out,'w'))
    else:
        fails+=1
        if fails>20 and a.excl>0.02: a.excl*=0.8; fails=0
        if a.excl<=0.02 and fails>3: break
json.dump(sols,open(a.out,'w'))
from collections import Counter
print(a.out,len(sols),Counter(len(S) for S in sols),'excl',round(a.excl,3),'time',round(time.time()-t0,1))
