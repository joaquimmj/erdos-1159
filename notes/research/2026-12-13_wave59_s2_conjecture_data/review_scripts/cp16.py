import sys,time
from ortools.sat.python import cp_model
from myplane import *
q,add,mul=gf(2,[1,1]); pts,idx,lines,dot=pg(q,add,mul); N=len(pts)
def run(s,tl,moments,nf=True):
    m=cp_model.CpModel(); X=[m.NewBoolVar('') for _ in range(N)]
    m.Add(sum(X)==s)
    t=[[None]*5 for _ in lines]
    for j,L in enumerate(lines):
        e=sum(X[i] for i in L); m.Add(e>=1); m.Add(e<=4)
        if moments:
            b=[m.NewBoolVar('') for _ in range(4)]; m.AddExactlyOne(b); m.Add(e==sum((k+1)*b[k] for k in range(4)))
            t[j]=b
    if moments:
        F=(-s*(s-1)+4*s*(q+1)-4*N)//2; K=(s*(s-1)-2*s*(q+1)+2*N)//2
        m.Add(sum(b[1]+b[2] for b in t)==F); m.Add(sum(b[2]+3*b[3] for b in t)==K)
    if nf:
        def lineof(a,b,c): return [i for i,p in enumerate(pts) if dot((a,b,c),p)==0]
        for L in (lineof(1,0,0),lineof(0,1,0),lineof(1,2,0)):
            assert idx[(0,0,1)] in L
            m.Add(sum(X[i] for i in L)==4)
        for p in ((0,0,1),(1,0,1),(1,0,0),(0,1,0)): m.Add(X[idx[p]]==1)
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=1
    t0=time.time(); r=sv.Solve(m); st=sv.StatusName(r)
    S=[i for i in range(N) if sv.Value(X[i])] if st in('OPTIMAL','FEASIBLE') else None
    if S:
        ld=[sum(i in S for i in L) for L in lines]; assert min(ld)>=1 and max(ld)<=4
    print(f's={s} moments={moments} nf={nf} {st} {time.time()-t0:.1f}s',flush=True)
for a in sys.argv[2:]:
    s,mo,nf=a.split(','); run(int(s),float(sys.argv[1]),mo=='1',nf=='1')
