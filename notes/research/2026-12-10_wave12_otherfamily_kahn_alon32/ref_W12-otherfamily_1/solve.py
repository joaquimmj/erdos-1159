import sys, numpy as np
from ortools.sat.python import cp_model
def solve(F, mode, timelimit=240):
    N=F.shape[0]; M=cp_model.CpModel(); x=[M.NewBoolVar("") for _ in range(N)]
    M.Add(x[0]==1)
    caps=[]
    for j in range(N):
        s=sum(int(F[j,c])*x[c] for c in range(N) if F[j,c])
        M.Add(s>=1); caps.append(s)
    if mode=="t": M.Minimize(sum(x))
    else:
        C=M.NewIntVar(0,2*N,"C")
        for s in caps: M.Add(s<=C)
        M.Minimize(C)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=timelimit; S.parameters.num_workers=2
    r=S.Solve(M)
    I=[c for c in range(N) if S.Value(x[c])]
    cap=max(sum(F[j,c] for c in I) for j in range(N))
    blocks=all(sum(F[j,c] for c in I)>=1 for j in range(N))
    return S.StatusName(r), S.ObjectiveValue(), S.BestObjectiveBound(), "t=",len(I), "cap=",cap, blocks
for q in map(int,sys.argv[1:]):
    F=np.load(f"F_{q}.npy")
    print(q,"min t:",solve(F,"t"),flush=True)
    print(q,"min cap:",solve(F,"cap"),flush=True)
