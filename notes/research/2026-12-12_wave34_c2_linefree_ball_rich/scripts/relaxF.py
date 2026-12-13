"""(iii), two-stage: fix the dual family F (a point set of size s meeting every line), then solve for U with
CP-SAT (minimising |U|): every point on >= t and <= p lines of U, |U| in the exact moment range for s and excess <= 7p/3, every P in F on
>= r = ceil((s-1)/3) lines of U.  Option 'sec2': also require every line of U to meet F in >= 2 points.
F candidates: repo cap-5 sets (results/q{p}_cap5.txt), trimmed/padded to size s, and greedy random
blocking sets with small maximal load.  Usage: python3 relaxF.py p s mode secs ntries [sec2]"""
import sys, os, random
from ortools.sat.python import cp_model
from common import PG, U_range, normalize, HERE

def read_set(G, fn):
    S = []
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'): continue
        S.append(G.idx[normalize(G, tuple(int(c) for c in line.split()[:3]))])
    return S

def loads(G, F):
    Fs = set(F); return [len(Fs.intersection(l)) for l in G.L]

def adjust(G, F, s, rnd, cap):
    """trim (keep blocking) or pad (keep max load <= cap) a blocking set to size s; None if stuck"""
    F = list(F); x = loads(G, F)
    while len(F) > s:
        cand = [P for P in F if all(x[j] >= 2 for j in G.ptlines[P])]
        if not cand: return None
        P = max(cand, key=lambda P: (sum(x[j] for j in G.ptlines[P]), rnd.random()))
        F.remove(P)
        for j in G.ptlines[P]: x[j] -= 1
    Fs = set(F)
    while len(F) < s:
        cand = [P for P in range(G.N) if P not in Fs and all(x[j] < cap for j in G.ptlines[P])]
        if not cand: return None
        P = min(cand, key=lambda P: (sum(x[j] for j in G.ptlines[P]), rnd.random()))
        F.append(P); Fs.add(P)
        for j in G.ptlines[P]: x[j] += 1
    return F

def greedy_blocking(G, s, rnd, cap):
    """random greedy blocking set of PG(2,p) with max load <= cap, then adjusted to size s"""
    F = []; Fs = set(); x = [0]*G.N
    while min(x) == 0:
        unb = [j for j in range(G.N) if x[j] == 0]
        best = None; bv = -1
        for P in rnd.sample(range(G.N), min(G.N, 60)):
            if P in Fs or any(x[j] >= cap for j in G.ptlines[P]): continue
            v = sum(1 for j in G.ptlines[P] if x[j] == 0) + rnd.random()
            if v > bv: bv, best = v, P
        if best is None: return None
        F.append(best); Fs.add(best)
        for j in G.ptlines[best]: x[j] += 1
    return adjust(G, F, s, rnd, cap)

def solveU(G, F, s, secs, sec2=False, seed=0):
    p = G.q; N = G.N
    Umin, Umax, t, Emin, Emax = U_range(p, s)
    r = -(-(s-1)//3); Fs = set(F); x = loads(G, F)
    m = cp_model.CpModel()
    u = [m.NewBoolVar(f"u{j}") for j in range(N)]
    for Q in range(N):
        c = sum(u[j] for j in G.ptlines[Q])
        m.Add(c >= (r if Q in Fs else t)); m.Add(c <= p)
    if sec2:
        for j in range(N):
            if x[j] < 2: m.Add(u[j] == 0)
    m.Add(sum(u) >= Umin); m.Add(sum(u) <= min(Umax, t*(p+1) + (7*p)//3))   # excess <= 7p/3 as well
    m.Minimize(sum(u))   # report the smallest excess found (the lower bound Umin stays imposed)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    U = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [j for j in range(N) if sv.Value(u[j])]
        # independent verification
        Us = set(U)
        assert Umin <= len(U) <= Umax and len(F) == s and min(x) >= 1
        for Q in range(N):
            c = sum(1 for j in G.ptlines[Q] if j in Us)
            assert (r if Q in Fs else t) <= c <= p
        if sec2: assert all(x[j] >= 2 for j in U)
    return sv.StatusName(st), U, (t, r, Umin, Umax)

if __name__ == '__main__':
    p, s, mode, secs, ntries = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
    sec2 = len(sys.argv) > 6 and sys.argv[6] == 'sec2'
    G = PG(p); rnd = random.Random(p*1000+s)
    for k in range(ntries):
        if mode == 'cap5':
            base = read_set(G, os.path.join(HERE, '..', '..', '..', '..', 'results', f'q{p}_cap5.txt'))
            F = adjust(G, base, s, rnd, 5) if k == 0 else adjust(G, adjust(G, base, len(base)-3-k % 4, rnd, 5) or base, s, rnd, 5)
        else:
            cap = int(mode[3:]) if mode.startswith('cap') else 5
            F = greedy_blocking(G, s, rnd, cap)
        if F is None:
            print(f"p={p} s={s} try {k}: no F of this size"); continue
        x = loads(G, F)
        st, U, (t, r, Umin, Umax) = solveU(G, F, s, secs, sec2, seed=k)
        info = ''
        if U:
            Us = set(U)
            info = (f" |U|={len(U)} E={len(U)-t*(p+1)} U-line F-loads={[sum(1 for j in U if x[j]==k2) for k2 in range(0, max(x)+1)]}")
        print(f"p={p} s={s} a={s-2*p:+d} F:{mode} try {k} maxload={max(x)} hist={[x.count(k2) for k2 in range(max(x)+1)]}"
              f" t={t} r={r} |U|in[{Umin},{Umax}] sec2={sec2} -> {st}{info}", flush=True)
        if U: break

def sat_blocking(G, s, cap, secs, seed=0):
    """CP-SAT: a blocking set of size s with all line loads <= cap (None if not found in time)"""
    m = cp_model.CpModel(); f = [m.NewBoolVar('') for _ in range(G.N)]
    for l in G.L:
        c = sum(f[i] for i in l); m.Add(c >= 1); m.Add(c <= cap)
    m.Add(sum(f) == s); m.Add(f[0] == 1)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return [i for i in range(G.N) if sv.Value(f[i])]
    return None
