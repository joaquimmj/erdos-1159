"""Brief BR-2 first test: (1..4)-sets in PG(2,25) invariant under the Frobenius phi: x -> x^5 (order 2,
fixes the Baer subplane PG(2,5) pointwise), i.e. characteristic 5 > C = 4 at a NON-prime order.
Controls with the same orbit shape (an involution):
  q = 9  : Frobenius x -> x^3 (characteristic 3, where c = 4 is known; expected SAT);
  p = 23 : the homology diag(-1, 1, 1) (order 2; prime order, char 23 > C).
  p = 11 : same homology (c(11) = 4 is known; is there an involution-invariant cap-4 set?).
Model: one Boolean per point orbit; for each line orbit one representative constraint 1 <= load <= 4.
CP-SAT, 1 worker, time limit per instance.  Run from scripts/."""
import sys, time, numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
from plane import PG2

def run(q, kind, C=4, tl=150.0):
    P = PG2(q); F = P.F
    def fpow(a, e):
        r = 1
        for _ in range(e): r = int(F.mul[r, a])
        return r
    if kind == 'frob':
        e = F.p
        img = [P.index(tuple(fpow(c, e) for c in v)) for v in P.pts]
    else:  # homology diag(-1,1,1)
        img = [P.index((int(F.neg[v[0]]), v[1], v[2])) for v in P.pts]
    assert all(img[img[i]] == i for i in range(P.N))
    orb = {}; reps = []
    for i in range(P.N):
        if i not in orb:
            o = sorted({i, img[i]}); k = len(reps); reps.append(o)
            for j in o: orb[j] = k
    m = cp_model.CpModel(); X = [m.NewBoolVar(f'o{k}') for k in range(len(reps))]
    seen = set(); nl = 0
    for L in range(P.N):
        pts = np.nonzero(P.inc[L])[0]
        key = tuple(sorted(img[j] for j in pts))
        if key in seen: continue
        seen.add(tuple(sorted(pts)))
        m.Add(sum(X[orb[j]] for j in pts) >= 1); m.Add(sum(X[orb[j]] for j in pts) <= C); nl += 1
    sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = tl
    sol.parameters.random_seed = 1
    t0 = time.time(); st = sol.Solve(m)
    res = sol.StatusName(st); extra = ''
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [j for k, o in enumerate(reps) if sol.Value(X[k]) for j in o]
        x = P.loads(S); assert x.min() >= 1 and x.max() <= C
        extra = f' |S|={len(S)} loads {dict(zip(*np.unique(x, return_counts=True)))}'
        with open(f'../out/sat_frob_q{q}_{kind}.txt', 'w') as f:
            f.write('# PG(2,%d) %s-invariant (1..%d)-set, homogeneous coordinates (field elements as integers, base-p digits)\n' % (q, kind, C))
            for j in S: f.write(' '.join(map(str, P.pts[j])) + '\n')
    print(f'q={q:2d} group={kind:9s} orbits={len(reps)} line-orbit constraints={nl} C={C}: {res} ({time.time()-t0:.1f}s){extra}', flush=True)

for q, kind in [(9, 'frob'), (11, 'homology'), (23, 'homology'), (25, 'frob')]:
    run(q, kind)
