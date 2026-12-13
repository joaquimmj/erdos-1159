"""Relaxation R_K^der (derived, the strongest coupling short of the original problem): F a set of s points of PG(2,p)
meeting every line, all loads <= cap, at least one line of load >= 5, and with the DERIVED sets
K = {F-load 3,4}, D = {F-load 2}:
 (a) every P in F: n3(P) >= sum_{k>=5}(k-1) n_k(P)   (= exact K-demand 3|P*∩K| + |P*∩D| >= s-1, Lemma K1)
 (b) |K| in the moment range [Kmin,Kmax] of (1..4)-sets of size s, |D| in the moment range of t2
 (c) [option 'fold'] every Q off F on >= t lines of F-load >= 2 (Ball fold of U, as in c2 R0)
If feasible at a prime p where c(PG(2,p)) = 5 (p = 13), the lens-visible data cannot separate it.
Usage: python3 rk_derived.py p s_lo s_hi cap secs [fold]"""
import sys
from ortools.sat.python import cp_model
from kcommon import *

def solve(G, s, cap, secs, fold=False, seed=0):
    p = G.q; N = G.N; mr = moment_K_range(p, s)
    if mr is None: return 'NOTYPES', None
    T = s-p-1; t = -(-T//3)
    m = cp_model.CpModel()
    f = [m.NewBoolVar('') for _ in range(N)]
    e = [[m.NewBoolVar('') for _ in range(cap+1)] for _ in range(N)]   # e[j][k] <=> load(j) == k
    for j, l in enumerate(G.L):
        m.AddExactlyOne(e[j]); m.Add(e[j][0] == 0)
        m.Add(sum(f[i] for i in l) == sum(k*e[j][k] for k in range(cap+1)))
    m.Add(sum(f) == s); m.Add(f[0] == 1)
    m.Add(sum(e[j][k] for j in range(N) for k in range(5, cap+1)) >= 1)
    M = 4*(p+1)*cap
    for P in range(N):
        L = G.ptlines[P]
        n3 = sum(e[j][3] for j in L); big = sum((k-1)*e[j][k] for j in L for k in range(5, cap+1))
        m.Add(n3 - big >= -M*(1 - f[P]))
        if fold:
            m.Add(sum(e[j][k] for j in L for k in range(2, cap+1)) >= t - (p+1)*f[P])
    Kc = sum(e[j][3] + e[j][4] for j in range(N)); Dc = sum(e[j][2] for j in range(N))
    m.Add(Kc >= mr['Kmin']); m.Add(Kc <= mr['Kmax'])
    m.Add(Dc >= min(a[1] for a in mr['types'])); m.Add(Dc <= max(a[1] for a in mr['types']))
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        F = [i for i in range(N) if sv.Value(f[i])]
        x, prof = profile(G, F)
        assert len(F) == s and min(x) >= 1 and max(x) <= cap and max(x) >= 5
        for P in F:
            c = prof[P] + [0]*8
            assert c[3] >= sum((k-1)*c[k] for k in range(5, len(c)))
            d_ex, _ = kdemand(s, c); assert c[3] + c[4] >= d_ex
        tt = [x.count(k) for k in range(max(x)+1)]
        assert mr['Kmin'] <= tt[3]+tt[4] <= mr['Kmax']
        return sv.StatusName(st), (F, tt)
    return sv.StatusName(st), None

if __name__ == '__main__':
    p, lo, hi, cap, secs = map(int, sys.argv[1:6]); fold = len(sys.argv) > 6 and sys.argv[6] == 'fold'
    G = PG(p)
    for s in range(lo, hi+1):
        st, out = solve(G, s, cap, secs, fold)
        mr = moment_K_range(p, s)
        msg = ''
        if out:
            F, tt = out
            msg = f"hist={tt} |K|={tt[3]+tt[4]} (range [{mr['Kmin']},{mr['Kmax']}]) t2={tt[2]} F={sorted(F)}"
        print(f"p={p} s={s} cap={cap} fold={fold} -> {st} {msg}", flush=True)
