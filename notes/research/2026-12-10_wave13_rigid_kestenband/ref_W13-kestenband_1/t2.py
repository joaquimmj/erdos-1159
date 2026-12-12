import sys,numpy as np, itertools, random
from fld import model
from ortools.sat.python import cp_model
def prof(q):
    N,m,D,Dp=model(q); h=np.bincount(D%m,minlength=m); return m,h
def tmin_exh(q,maxk):
    m,h=prof(q)
    mask=[sum(1<<g for g in range(m) if h[(P+g)%m]) for P in range(m)]  # load of line g from arc P = h[P+g]
    FULL=(1<<m)-1
    for k in range(1,maxk+1):
        for c in itertools.combinations(range(1,m),k-1):
            u=mask[0]
            for P in c: u|=mask[P]
            if u==FULL: return k,(0,)+c
    return None
def cap_opt(q,C,tl=120):
    m,h=prof(q)
    md=cp_model.CpModel(); x=[md.NewBoolVar('') for _ in range(m)]
    md.Add(x[0]==1)
    for g in range(m):
        L=sum(int(h[(P+g)%m])*x[P] for P in range(m) if h[(P+g)%m])
        md.Add(L>=1); md.Add(L<=C)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(md); return s.StatusName(r)
mode=sys.argv[1]
if mode=='t':
    for q in map(int,sys.argv[2:]): print(q,tmin_exh(q,5 if q<=9 else 4),flush=True)
else:
    for a in sys.argv[2:]:
        q,C=map(int,a.split(':')); print(q,C,cap_opt(q,C),flush=True)
