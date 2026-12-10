"""Positive controls: actual cap-4 sets at q=7 (s=16) and q=11 Klein (s=21).
Plug the real point profiles into every constraint (base + pair rows), then run the LPs."""
import sys, numpy as np
sys.path.insert(0, '/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pg import incidence, index_of
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *

def load(path, p):
    pts = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'): continue
        pts.append(index_of([int(t) for t in line.split()[:3]], p))
    return sorted(set(pts))

for f, q in (('q7_cap4.txt', 7), ('q11_cap4.txt', 11)):
    S = load('/home/user/erdos-1159/results/' + f, q)
    L = incidence(q); N = q * q + q + 1; s = len(S)
    inS = np.zeros(N, bool); inS[S] = True
    loads = inS[L].sum(1)
    t = tuple(int((loads == i).sum()) for i in range(1, 5))
    assert loads.min() >= 1 and loads.max() <= 4
    # point profiles
    prof = {}
    for P in range(N):
        lines = np.nonzero((L == P).any(1))[0]
        a = tuple(int((loads[lines] == i).sum()) for i in range(1, 5))
        prof[('S' if inS[P] else 'O', a)] = prof.get(('S' if inS[P] else 'O', a), 0) + 1
    print(f, 'q', q, 's', s, 't', t, 'distinct profiles', len(prof))
    for k, v in sorted(prof.items()): print('   ', k, v)
    tF = tuple(F(v) for v in t)
    assert t_from(q, s, t[1]) == tF, (t_from(q, s, t[1]), t)
    for name, kw, tv in (('base', dict(), None), ('pairs', dict(tfix=tF, pairs=True), tF)):
        rows, b, cols = build(q, s, **kw)
        z = [F(prof.get(c, 0)) if c[0] != 't' else F(t[c[1] - 1]) for c in cols]
        assert sum(prof.values()) == N and all(k in cols for k in prof), 'profile not in column set'
        ok = check_feasible_exact(rows, b, z)
        st, _ = lp_solve(rows, b)
        print('  ', name, 'actual set satisfies all rows exactly:', ok, '| LP:', st, '| rows', len(rows), 'cols', len(cols))
