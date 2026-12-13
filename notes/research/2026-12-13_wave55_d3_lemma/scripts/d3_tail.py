"""Necessary condition for D3 via the uniform LP dual (Prop 3 of the memo).
For a line set W of size f in PG(2,q) with degree d(P) = #W-lines through P:
   sum d = f(q+1),  sum d(d-1) = f(f-1)        (universal: depends on f only)
   tau_3*(W) >= Delta/(q+1),  Delta = sum (3-d)^+ = 3N - f(q+1) + E+,  E+ = sum (d-3)^+.
D3 (sigma_3 < 0) therefore forces E+ < (q+1)(3.5(q+1) - f) - 3N + f(q+1).
Prints, for D(S) and for 5 random line sets of the same size: E+/N, the E+ threshold/N, the LP value tau_3*.
Usage: python3 d3_tail.py SETFILE"""
import sys, numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A

def lpval(P, W):
    inc = P.inc.astype(np.int64); d = inc[W].sum(0); need = np.maximum(3 - d, 0)
    free = np.setdiff1d(np.arange(P.N), W); rows = need > 0
    if not rows.any(): return 0.0
    r = linprog(np.ones(len(free)), A_ub=-inc[free].T[rows], b_ub=-need[rows], bounds=(0, 1), method='highs')
    return r.fun

def stats(P, W):
    q, N = P.q, P.N; d = P.inc[W].astype(np.int64).sum(0); f = len(W)
    Ep = np.maximum(d - 3, 0).sum()
    thr = (q + 1) * (3.5 * (q + 1) - f) - 3 * N + f * (q + 1)
    return Ep / N, thr / N, lpval(P, W), d.max()

rng = np.random.default_rng(55)
planes = {}
seen = 0
for line in open(sys.argv[1]):
    line = line.split('#')[0].strip()
    if not line: continue
    if ':' in line:
        head, idx = line.split(':'); q, s, seed = map(int, head.split())
        P = planes.setdefault(q, PG2(q)); S = list(map(int, idx.split())); name = f"q{q}_s{s}_seed{seed}"
    else:
        name, q, p = line.split(); q = int(q); P = planes.setdefault(q, PG2(q))
        S = S_A(P) if p == 'S_A' else read_homog(P, p)
    x = P.loads(S); D = np.where((x == 2) | (x == 3))[0]
    e, thr, lp, md = stats(P, D)
    thrD = 3.5 * (P.q + 1) - len(D)
    rnd = [stats(P, rng.choice(P.N, len(D), replace=False)) for _ in range(5)]
    print(f"{name:22s} q={P.q:2d} f={len(D):3d} | D: E+/N={e:.3f} (D3 needs < {thr:.3f}) maxd={md:2d} LP={lp:6.2f} (D3 needs tau3 < {thrD:.1f}) "
          f"| random-W: E+/N={np.mean([r[0] for r in rnd]):.3f} LP={np.mean([r[2] for r in rnd]):6.2f}", flush=True)
