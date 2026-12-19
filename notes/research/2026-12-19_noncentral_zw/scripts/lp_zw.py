#!/usr/bin/env python3
"""LP over limit type laws with the generic-direction weighted bound ZW (memo 2026-12-19_noncentral_zw).
Usage: python3 -I lp_zw.py      (scipy/HiGHS, about 2 min)

Non-central classes (one colour, N = 2 mod 3), variables x_N >= 0 and a second-moment deficit r >= 0
(points of unbounded multiplicity). Everything up to o(1); d = lim D/p, nu = d - 2.
  M    : sum x = 1, sum N x = d, sum N(N-1) x + r = d^2
  C2   : 2 x_2 <= d(d-2)                                  [selection Th. 4 of the external notes]
  Z    : sum_{N>=5} x_N <= nu^2/2                           [Lemma Z, memo 2026-12-19_trilinear_lock_step2 §5]
  ZW   : sum_{N>=5} (N-3) x_N <= nu^2                       [this memo §4, no squarefree hypothesis]
  LEW1 : E(N-h)_+^2 + r <= 4d sqrt(3 E(N-h)_+), h >= 4      [conditional on Lewko v3; max N = o(p)]
  NODEF: r = 0
Central class: adds ZWc, sum_t (R+B-3)_+ x_t <= (d-2)^2, to the LP of 2026-12-19_cap4_chain/scripts/lp_types.py.
"""
import math, os, sys
import numpy as np
from scipy.optimize import linprog

TYPES = sorted(set(list(range(2, 61, 3)) + [62, 80, 101, 131, 200, 302, 500, 800, 1301, 2000, 3002]))
TAU0 = [10.0 ** (-k / 4) for k in range(-2, 33)]
HS = (4, 5, 6, 7, 8, 10, 12, 16, 24, 40, 80, 160, 320)
N = np.array(TYPES, float); nt = len(N); nv = nt + 1

def solve(d, use, obj=None):
    nu = d - 2
    Aeq = np.zeros((3, nv)); Aeq[0, :nt] = 1; Aeq[1, :nt] = N; Aeq[2, :nt] = N * (N - 1); Aeq[2, nt] = 1
    beq = np.array([1, d, d * d]); A = []; b = []
    def row(): return np.zeros(nv)
    if d < 3 - 1e-12:
        if 'C2' in use: r = row(); r[TYPES.index(2)] = 2; A.append(r); b.append(d * (d - 2))
        if 'Z' in use: r = row(); r[:nt] = (N >= 5); A.append(r); b.append(nu * nu / 2)
        if 'ZW' in use: r = row(); r[:nt] = np.where(N >= 5, N - 3, 0); A.append(r); b.append(nu * nu)
    if 'LEW1' in use:
        K = 4 * d * math.sqrt(3)
        for h in HS:
            M = np.maximum(N - h, 0)
            for t0 in TAU0:
                r = row(); r[:nt] = M * M - K * M / (2 * math.sqrt(t0)); r[nt] = 1; A.append(r); b.append(K * math.sqrt(t0) / 2)
    bounds = [(0, None)] * nt + [(0, 0) if 'NODEF' in use else (0, None)]
    c = np.zeros(nv) if obj is None else obj
    res = linprog(c, A_ub=np.array(A) if A else None, b_ub=np.array(b) if b else None,
                  A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
    return res if res.status == 0 else None

def mind(use, lo=2.40, hi=3.0, tol=1e-6):
    if solve(hi - 1e-9, use) is None: return None
    if solve(lo, use) is not None: return lo
    a, bb = lo, hi - 1e-9
    while bb - a > tol:
        m = (a + bb) / 2
        if solve(m, use) is None: a = m
        else: bb = m
    return bb

if __name__ == '__main__':
    print("== 1. Non-central classes: smallest feasible d ==")
    for lab, use in [("C2", {'C2'}), ("C2 + Z", {'C2', 'Z'}), ("C2 + ZW", {'C2', 'ZW'}),
                     ("C2 + Z + ZW + LEW1", {'C2', 'Z', 'ZW', 'LEW1'}), ("C2 + Z + ZW + NODEF", {'C2', 'Z', 'ZW', 'NODEF'})]:
        m = mind(use)
        o = np.zeros(nv); o[TYPES.index(2)] = -1
        r = solve(min(m + 1e-5, 2.9999), use, o)
        law = [(TYPES[i], round(float(r.x[i]), 5)) for i in range(nt) if r.x[i] > 1e-7]
        print(f"  {lab:22s}: d = {m:.6f}   extremal law (max x_2): {law}, deficit {float(r.x[nt]):.4f}", flush=True)

    print("== 2. Central class: effect of ZWc on the LP of 2026-12-19_cap4_chain ==")
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2026-12-19_cap4_chain', 'scripts'))
    import lp_types as LT
    base_linprog = LT.linprog; EXTRA = []
    def patched(c, A_ub=None, b_ub=None, **kw):
        for rt, rhs in EXTRA:
            r = np.zeros(len(c)); r[:len(rt)] = rt
            A_ub = r[None, :] if A_ub is None else np.vstack([A_ub, r]); b_ub = np.array([rhs]) if b_ub is None else np.append(b_ub, rhs)
        return base_linprog(c, A_ub=A_ub, b_ub=b_ub, **kw)
    LT.linprog = patched
    class LPZ(LT.LP):
        def solve(self, a, b, use, obj=None, lewko=False, d3_strict=True):
            EXTRA.clear()
            if 'ZWc' in use and a + b < 3 - 1e-9: EXTRA.append((np.maximum(self.N - 3, 0), (a + b - 2) ** 2))
            res = super().solve(a, b, use - {'ZWc'}, obj, lewko, d3_strict); EXTRA.clear(); return res
    C = LPZ(True); ALL = {'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C9'}
    for lab, use in [("all constraints", ALL), ("all constraints + ZWc", ALL | {'ZWc'})]:
        print(f"  {lab:24s}: (d, b) = {LT.min_d_central(C, use, False, lo=2.60)}", flush=True)
    iz = C.idx((1, 1)); o = np.zeros(C.nv); o[iz] = 1
    for d in (2.70, 2.80, 2.90, 2.97):
        out = []
        for use in (ALL, ALL | {'ZWc'}):
            bs = [b for b in np.arange(0.6, d / 2 + 1e-9, 0.02) if C.solve(d - b, b, use, lewko=True) is not None]
            zmax = max(-C.solve(d - b, b, use, obj=-o, lewko=True).fun for b in bs[::3] + [bs[-1]])
            out.append(f"b in [{min(bs):.2f},{max(bs):.2f}], z_max {zmax:.4f}")
        print(f"  d = {d}: without ZWc {out[0]} ; with ZWc {out[1]}", flush=True)
