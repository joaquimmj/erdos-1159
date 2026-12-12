import sys, time, os, orb, numpy as np
from ortools.sat.python import cp_model
def run_cp(p, K, spec, secs, workers=1, st=None, hint=None):
    t0=time.time(); st = st or orb.structure(p, spec); nP=st['nP']
    m=cp_model.CpModel(); x=[m.NewBoolVar(f'x{i}') for i in range(nP)]
    for nz,c in st['rows']:
        e=sum(int(w)*x[int(o)] for o,w in zip(nz,c)); m.Add(e>=1); m.Add(e<=K)
    if hint is not None:
        for i in range(nP): m.AddHint(x[i], int(i in hint))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=secs; s.parameters.num_workers=workers
    r=s.Solve(m); name=s.StatusName(r)
    out=f"CP p={p} K={K} spec={spec} nP={nP} nL={st['nL']} {name} t={time.time()-t0:.0f}"
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        orbs=[i for i in range(nP) if s.Value(x[i])]; S=orb.expand(st,orbs); ok,_=orb.check(st['P'],S,p,K); assert ok
        fn=os.path.join(orb.HERE,'wit',f'p{p}_K{K}_{spec.replace(":","_").replace("+","-")}.txt'); orb.save(S,fn,f"PG(2,{p}) cap {K} |S|={len(S)} invariant under {spec} (cpsat)")
        out+=f" WITNESS {fn} size={len(S)}"
    return out
if __name__=='__main__':
    print(run_cp(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4])),flush=True)
