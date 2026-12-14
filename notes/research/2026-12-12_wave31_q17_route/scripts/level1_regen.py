#!/usr/bin/env python3
"""Regenerate the level-1 (E0)-(E2) Farkas certificates for cap-4 blocking sets of PG(2,P) with the repo's cert.py /
ilp_pairs.py, retrying rounding failures with randomised objectives and larger denominators.
Run inside a COPY of results/counting (it writes certs_p{P}.json in the cwd), e.g.
  cp -r <repo>/src <work>/ ; cp -r <repo>/results/counting <work>/results/ ; cd <work>/results/counting
  P=17 python3 <this> ; python3 verify_certs.py 17
Exactness comes only from verify_certs.py (stdlib Fractions, rebuilds every row)."""
import os, sys, json, random
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, os.getcwd())
import cert as C
I = C.I; p = C.p; N = C.N

def farkas2(s, t, k, tries=40):
    V, nA, M, r, g = C.system(s, t, k)
    m, n = len(M), len(V); Mt = np.array(M, float).T
    use_z = k is not None; nv = m + (1 if use_z else 0)
    Aub = np.hstack([Mt, np.array(g, float)[:, None]]) if use_z else Mt
    Aeq = np.array([list(map(float, r)) + ([1.0] if use_z else [])])
    bounds = [(-1e4, 1e4)]*m + ([(0, 1e4)] if use_z else [])
    rng = random.Random(1159)
    for it in range(tries):
        c = np.zeros(nv) if it == 0 else np.array([rng.uniform(-1, 1) for _ in range(nv)])
        # push slack: require Mt y + z g <= -eps (scaled), which makes rounding robust
        eps = 0.0 if it == 0 else 1e-3
        res = linprog(c, A_ub=Aub, b_ub=-eps*np.ones(n), A_eq=Aeq, b_eq=[1.0], bounds=bounds, method='highs')
        if res.status != 0: continue
        for D in (10**3, 10**5, 10**7, 10**9, 10**11):
            y = [F(v).limit_denominator(D) for v in res.x]
            if use_z and y[-1] < 0: y[-1] = F(0)
            z = y[-1] if use_z else F(0); yy = y[:m]
            w = [sum(yy[a]*M[a][q] for a in range(m)) + z*g[q] for q in range(n)]
            val = sum(yy[a]*r[a] for a in range(m)) + z
            if max(w) <= 0 and val > 0: return [str(v) for v in yy], str(z)
    return 'round-fail'

if __name__ == '__main__':
    out, fails = [], []
    cases = [tuple(int(w[2:]) for w in l.split()[:2]) for l in os.popen(f'python3 ../../src/gen_cube.py {p} --list') if l.startswith('k=')]
    def add(s, t, k):
        c = C.farkas(s, t, k)
        if not isinstance(c, tuple) and c == 'round-fail': c = farkas2(s, t, k)
        if isinstance(c, tuple): out.append({'s': s, 't': list(t), 'k': k, 'y': c[0], 'z': c[1]})
        else: fails.append((s, t, k, c))
    for s in range(1, N):
        for t in I.tvecs(s):
            if not I.feasible(s, t)[0]: add(s, t, None)
    for k, s in cases:
        for t in I.tvecs(s):
            if 4*t[3] > k*s: continue
            if any(o['s'] == s and tuple(o['t']) == tuple(t) and o['k'] is None for o in out): continue
            if not I.feasible(s, t, k)[0]: add(s, t, k)
    json.dump(out, open(f'certs_p{p}.json', 'w'), indent=0)
    print(len(out), 'certificates;', 'fails (None = LP-feasible, ILP-infeasible: needs level 2):', fails)
