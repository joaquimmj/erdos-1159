import sys; sys.path.insert(0,'.')
from ind import *
def maxsg(p,C,tl,nf=True,k=None):
    P=pts(p); L=lines_through(P,p)
    m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in P]
    for l in L:
        y=m.NewBoolVar(''); s=sum(x[i] for i in l); m.Add(s>=3*y); m.Add(s<=1+(C-1)*y)
    if nf:
        for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1)]: m.Add(x[P.index(nrm(v,p))]==1)
    else:  # non-collinear: some 3 points not collinear -> enforce via: not all in one line: sum>=C+1 suffices when C<p+1
        pass
    if k: m.Add(sum(x)>=k)
    else: m.Maximize(sum(x))
    sv=cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=tl
    st=sv.Solve(m); T=[P[i] for i in range(len(P)) if st in (cp_model.OPTIMAL,cp_model.FEASIBLE) and sv.Value(x[i])]
    return sv.StatusName(st),len(T),(spec(T,p)[0] if T else {})
for (p,C) in [(5,3),(7,3),(5,4)]:
    print(p,C,maxsg(p,C,120),flush=True)
print('11,3,>=19',maxsg(11,3,240,k=19),flush=True)
