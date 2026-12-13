import sys, json, itertools, time
from ortools.sat.python import cp_model
from chk import plane, check
def profiles_lowV(q):
    out=[]
    for sig in (0,1):
        for a in itertools.product(range(q+2),repeat=4):
            if sum(a)!=q+1: continue
            tot=sum((k+1)*a[k] for k in range(4)); sq=sum((k+1)**2*a[k] for k in range(4))
            if sq*(q+1)-tot*tot < 2*(q+1): out.append((sig,a))
    return out
def solve(q,C,d,others=None,units=(),T=60,seed=0):
    pts,L,thr=plane(q); N=len(pts)
    m=cp_model.CpModel(); x=[m.NewBoolVar(f'x{i}') for i in range(N)]
    n=[m.NewIntVar(0,q+1,f'n{j}') for j in range(N)]
    for j in range(N): m.Add(n[j]==sum(x[i] for i in L[j]))
    exact=set(j for c in C for j in thr[c])
    for j in exact: m.Add(n[j]>=1); m.Add(n[j]<=4)
    O=C[0]; m.Add(x[O]==0)
    for j in thr[O]: m.Add(n[j]==2)
    if others is not None:
        for c in C[1:]:
            # profile choice
            sel=[m.NewBoolVar('') for _ in others]; m.AddExactlyOne(sel)
            ind={(j,k):m.NewBoolVar('') for j in thr[c] for k in range(1,5)}
            for j in thr[c]:
                m.AddExactlyOne([ind[j,k] for k in range(1,5)])
                m.Add(n[j]==sum(k*ind[j,k] for k in range(1,5)))
            for k in range(1,5):
                m.Add(sum(ind[j,k] for j in thr[c])==sum(pr[1][k-1]*s for pr,s in zip(others,sel)))
            m.Add(x[c]==sum(pr[0]*s for pr,s in zip(others,sel)))
    for u in units: m.Add(x[u]==1)
    far=[j for j in range(N) if j not in exact]
    if d>=1:
        g={}
        if d>=2:
            tab=[(v-1)*(4-v) for v in range(q+2)]
            for j in far:
                g[j]=m.NewIntVar(min(tab),max(tab),''); m.AddElement(n[j],tab,g[j])
        for i in range(N):
            F=[j for j in thr[i] if j not in exact]
            if not F: continue
            m.Add(sum(n[j] for j in F)>=len(F)); m.Add(sum(n[j] for j in F)<=4*len(F))
            if d>=2: m.Add(sum(g[j] for j in F)>=0)
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=T; s.parameters.random_seed=seed
    t=time.time(); st=s.Solve(m)
    res={'q':q,'C':C,'d':d,'status':s.StatusName(st),'sec':round(time.time()-t,1)}
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        S=[i for i in range(N) if s.Value(x[i])]
        res['S']=S; res['check']=check(q,S,C,d)
        if others is not None:
            # check other profiles
            ld=[sum(1 for i in L[j] if i in set(S)) for j in range(N)]
            prs=[]
            for c in C[1:]:
                a=[0]*4
                for j in thr[c]: a[ld[j]-1]+=1
                prs.append((int(c in S),tuple(a)))
            res['other_profiles']=prs; res['others_ok']=all((pr[0],pr[1]) in [(o[0],tuple(o[1])) for o in others] for pr in prs)
    return res
