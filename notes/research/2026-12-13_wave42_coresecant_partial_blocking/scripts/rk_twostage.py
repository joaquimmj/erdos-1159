"""R_K with the Ball fold, two-stage: stage 1 = the wave-34 c2 R0 solver (relaxF.solveU: U t-fold, line-free, rich,
moment range, E <= 7p/3; |U| forced to each admissible value in turn); stage 2 = split U into K ∪ D with
3|P*∩K| + |P*∩D| >= s-1 for P in F and (|K|,|D|) = (t3+t4, t2) of the moment type with t2+t3+t4 = |U|.
F = repo 29-point (1..5)-set of PG(2,13), or c2-generator F. Usage: python3 rk_twostage.py secs1 secs2 [p s]"""
import sys, os, random
from ortools.sat.python import cp_model
from kcommon import *
import rk_abstract as R

def stage2(G, F, U, secs):
    s = len(F); Fs = set(F); mr = moment_K_range(G.q, s)
    ty = [a for a in mr['types'] if a[1]+a[2]+a[3] == len(U)]
    if not ty: return 'NOTYPE', None
    t1, t2, t3, t4 = ty[0]
    m = cp_model.CpModel(); k = {j: m.NewBoolVar('') for j in U}
    for P in F:
        Lu = [j for j in G.ptlines[P] if j in k]
        m.Add(3*sum(k[j] for j in Lu) + sum(1-k[j] for j in Lu) >= s-1)
    m.Add(sum(k.values()) == t3+t4)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        K = {j for j in U if sv.Value(k[j])}
        for P in F:
            a = sum(1 for j in G.ptlines[P] if j in K); b = sum(1 for j in G.ptlines[P] if j in U and j not in K)
            assert 3*a + b >= s-1
        return sv.StatusName(st), (len(K), len(U)-len(K), ty[0])
    return sv.StatusName(st), None

def stage1_fixed(G, F, s, size, secs):
    """c2's solveU model with |U| == size (copied constraints, plus the equality)"""
    p = G.q; N = G.N; Umin, Umax, t, Emin, Emax = c2common.U_range(p, s)
    r = -(-(s-1)//3); Fs = set(F)
    m = cp_model.CpModel(); u = [m.NewBoolVar('') for _ in range(N)]
    for Q in range(N):
        c = sum(u[j] for j in G.ptlines[Q]); m.Add(c >= (r if Q in Fs else t)); m.Add(c <= p)
    m.Add(sum(u) == size)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [j for j in range(N) if sv.Value(u[j])]
    return None

if __name__ == '__main__':
    s1, s2 = float(sys.argv[1]), float(sys.argv[2])
    if len(sys.argv) > 4:
        p, s = int(sys.argv[3]), int(sys.argv[4]); G = PG(p); rnd = random.Random(p*1000+s)
        F = None
        for cap in (5, 5, 5, 5, 6, 6, 6):
            F = R.relaxF.greedy_blocking(G, s, rnd, cap)
            if F: break
        lab = 'c2-generator F'
    else:
        G = PG(13); p = 13
        F = R.relaxF.read_set(G, os.path.join(RES, '..', '..', 'results', 'q13_cap5.txt')); s = len(F)
        lab = 'repo cap-5 set'
    mr = moment_K_range(p, s); Umin, Umax, t, Emin, Emax = c2common.U_range(p, s)
    for size in range(Umin, min(Umax, t*(p+1) + (7*p)//3) + 1):
        U = stage1_fixed(G, F, s, size, s1)
        if U is None: print(f"p={p} s={s} {lab} |U|={size}: stage1 none", flush=True); continue
        st, out = stage2(G, F, set(U), s2)
        print(f"p={p} s={s} {lab} |U|={size} (E={size-t*(p+1)}): stage2 {st} {out if out else ''}", flush=True)
        if out: break
