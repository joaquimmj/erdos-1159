# Group-invariant CP-SAT search for (1..C)-sets in PG(2,q), q = 27, 81.
# A random semilinear element g: x -> M x^(p^e) generates H = <g> (of a prescribed small order);
# variables are H-orbits of points; one constraint per H-orbit of lines.
# Usage: symsat.py q C ngroups orders(comma) lo hi tlimit seed outjson [esel]
import sys, json, time, random, numpy as np
from pg3 import PG, det3, orbits
from ortools.sat.python import cp_model

def perm_order(pm, cap=200):
    cur = pm.copy(); ident = np.arange(len(pm))
    for k in range(1, cap + 1):
        if np.array_equal(cur, ident): return k
        cur = pm[cur]
    return None

def rand_elem(G, rng, e):
    F = G.F
    while True:
        M = [[rng.randrange(G.q) for _ in range(3)] for _ in range(3)]
        if det3(F, M): return M

def solve(G, C, orbs, lorbs, lo, hi, tl, extra_cuts=()):
    m = cp_model.CpModel(); X = [m.NewBoolVar(f"o{i}") for i in range(len(orbs))]
    oid = np.empty(G.N, dtype=np.int64)
    for i, o in enumerate(orbs): oid[o] = i
    for lo_ in lorbs:
        L = lo_[0]; cnt = np.bincount(oid[G.lines[L]], minlength=len(orbs))
        nz = np.nonzero(cnt)[0]
        e = sum(int(cnt[i]) * X[i] for i in nz)
        m.Add(e >= 1); m.Add(e <= C)
    sz = sum(len(o) * X[i] for i, o in enumerate(orbs))
    m.Add(sz >= lo); m.Add(sz <= hi)
    for cut in extra_cuts:
        m.Add(sum(X[i] for i in cut) <= len(cut) - 1)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 1
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = [i for i in range(len(orbs)) if s.Value(X[i])]
        return 'SAT', chosen
    return ('UNSAT' if r == cp_model.INFEASIBLE else 'UNKNOWN'), None

if __name__ == '__main__':
    q, C, ng = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    orders = [int(t) for t in sys.argv[4].split(',')]
    lo, hi, tl, seed, outf = int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
    esel = [int(t) for t in sys.argv[10].split(',')] if len(sys.argv) > 10 else [0, 1]
    rng = random.Random(seed); G = PG(q); res = []
    try: res = json.load(open(outf))
    except Exception: pass
    t0 = time.time(); tried = 0
    while tried < ng:
        e = rng.choice(esel); M = rand_elem(G, rng, e)
        pm = G.apply(M, e); k = perm_order(pm)
        if k is None or k not in orders: continue
        tried += 1
        lp = G.line_perm(pm)
        orbs, _ = orbits([pm], G.N); lorbs, _ = orbits([lp], G.N)
        st, ch = solve(G, C, orbs, lorbs, lo, hi, tl)
        rec = dict(q=q, C=C, M=M, e=e, order=k, norb=len(orbs), lo=lo, hi=hi, status=st)
        if ch is not None:
            S = sorted(int(P) for i in ch for P in orbs[i]); ld = G.loads(S)
            assert ld.min() >= 1 and ld.max() <= C
            rec['S'] = S; rec['s'] = len(S)
        res.append(rec)
        print(f"[{time.time()-t0:6.1f}s] order {k} e={e} orbits {len(orbs)} window [{lo},{hi}] -> {st} {rec.get('s','')}", flush=True)
        json.dump(res, open(outf, 'w'))
