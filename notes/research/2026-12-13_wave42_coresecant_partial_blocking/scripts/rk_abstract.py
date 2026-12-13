"""Relaxation R_K (abstract, the fair test of any 'partial multiple blocking' bound): given F (s points meeting every
line), find disjoint line sets K (the core, weight 3) and D (the 2-secant class, weight 1) with
 (a) every P in F: 3|P*∩K| + |P*∩D| >= s-1          [exact K-demand ceil((s-1-n2)/3) with n2 = |P*∩D|]
 (b) every Q off F on >= t and <= p lines of U = K ∪ D (Ball fold t = ceil(T/3), line-free branch as in c2 R0)
 (c) (|K|, |D|) = (t3+t4, t2) for a moment-feasible type of a (1..4)-set of size s
     (equivalently 3|K| + 2|D| = 3Q2 - 2Q3, |K| ≡ Q2 mod 2, t4 in range)
 (d) richness |P*∩U| >= r (c2 R0) -- implied by (a) only up to rounding, imposed explicitly
optional coupling 'cpl': K ⊆ {F-load >= 3}, D ⊆ {F-load >= 2}.
F: the c2 R0 generator (greedy blocking set, max load 5, c2's seeds), or a real set.
Usage: python3 rk_abstract.py p s_lo s_hi secs [cpl] [nofold]"""
import sys, os, random, importlib.util
from ortools.sat.python import cp_model
from kcommon import *
spec = importlib.util.spec_from_file_location('relaxF', os.path.join(C2, 'relaxF.py'))
relaxF = importlib.util.module_from_spec(spec); spec.loader.exec_module(relaxF)

def solve(G, F, secs, cpl=False, seed=0, fold=True):
    p = G.q; N = G.N; s = len(F); Fs = set(F)
    x = [len(Fs.intersection(l)) for l in G.L]
    mr = moment_K_range(p, s)
    T = s-p-1; t = -(-T//3); r = -(-(s-1)//3)
    m = cp_model.CpModel()
    k = [m.NewBoolVar('') for _ in range(N)]; d = [m.NewBoolVar('') for _ in range(N)]
    for j in range(N):
        m.Add(k[j] + d[j] <= 1)
        if cpl:
            if x[j] < 3: m.Add(k[j] == 0)
            if x[j] < 2: m.Add(d[j] == 0)
    for Q in range(N):
        L = G.ptlines[Q]
        if Q in Fs:
            m.Add(3*sum(k[j] for j in L) + sum(d[j] for j in L) >= s-1)
            m.Add(sum(k[j]+d[j] for j in L) >= r)
        elif fold:
            m.Add(sum(k[j]+d[j] for j in L) >= t); m.Add(sum(k[j]+d[j] for j in L) <= p)
    t4 = m.NewIntVar(min(a[3] for a in mr['types']), max(a[3] for a in mr['types']), 't4')
    m.Add(sum(k) == mr['Q2'] - 2*t4); m.Add(sum(d) == 3*t4 - mr['Q3'])
    for j in range(N):                       # solver hint: K = F-load >= 3, D = F-load 2
        m.AddHint(k[j], 1 if x[j] >= 3 else 0); m.AddHint(d[j], 1 if x[j] == 2 else 0)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    out = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        K = [j for j in range(N) if sv.Value(k[j])]; D = [j for j in range(N) if sv.Value(d[j])]
        Ks, Ds = set(K), set(D)
        # independent verification
        for Q in range(N):
            a = sum(1 for j in G.ptlines[Q] if j in Ks); b = sum(1 for j in G.ptlines[Q] if j in Ds)
            if Q in Fs: assert 3*a + b >= s-1 and a + b >= r
            elif fold: assert t <= a + b <= p
        assert any(len(K) == a[2]+a[3] and len(D) == a[1] for a in mr['types'])
        out = (len(K), len(D), [sum(1 for j in K if x[j] == v) for v in range(max(x)+1)],
               [sum(1 for j in D if x[j] == v) for v in range(max(x)+1)])
    return sv.StatusName(st), out, mr

if __name__ == '__main__':
    p, lo, hi, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    cpl = 'cpl' in sys.argv[5:]; fold = 'nofold' not in sys.argv[5:]
    G = PG(p)
    for s in range(lo, hi+1):
        rnd = random.Random(p*1000+s); F = None
        for cap in (5, 5, 5, 5, 6, 6, 6):
            F = relaxF.greedy_blocking(G, s, rnd, cap)
            if F: break
        if F is None: print(f"p={p} s={s}: no F"); continue
        x = [len(set(F).intersection(l)) for l in G.L]
        st, out, mr = solve(G, F, secs, cpl, fold=fold)
        msg = (f"|K|={out[0]} |D|={out[1]} K by F-load={out[2]} D by F-load={out[3]}" if out else "")
        print(f"p={p} s={s} cpl={cpl} fold={fold} F hist={[x.count(v) for v in range(max(x)+1)]} Krange=[{mr['Kmin']},{mr['Kmax']}] -> {st} {msg}", flush=True)
