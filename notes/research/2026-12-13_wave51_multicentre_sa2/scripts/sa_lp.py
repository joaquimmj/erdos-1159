"""Degree-2 Sherali-Adams lift (LP) of the multi-centre relaxation R(q, centres, U2, d) of mc.py.

Lifted variables: x_a (points) and z_ab = "x_a x_b" (a < b).  Constraints (all valid for 0/1 points):
  * McCormick: z_ab <= x_a, z_ab <= x_b, z_ab >= x_a + x_b - 1, z_ab >= 0          (box x box)
  * level 1:   x_a * g >= 0 and (1 - x_a) * g >= 0 for every exact-line bound g in {n_L - 1, 4 - n_L}
  * level 2 on centre-line pairs: g * h >= 0 for every pair of exact-line bounds g, h (L = M allowed:
               (n_L - 1)(4 - n_L) >= 0 is the line's own second moment)
  * U2 equalities e (x_O = 0, n_L = 2 for L through O, units) multiplied by 1, x_a, (1 - x_a)
  * tier d far aggregates sum_{L in F_P} p(n_L) >= 0 (degree <= 2 for d <= 2; d = 3 is not lifted here)
n_L^2 is linearised as sum_{a in L} x_a + 2 sum_{a<b in L} z_ab, and n_L n_M as sum_{a in L, b in M} z_ab.
If the LP is infeasible, a Farkas certificate (dual ray) is a short proof that R is UNSAT."""
import itertools
import sys
import json
import time
import numpy as np
import highspy
from plane import Plane


def build_lp(q, centres, d=2, units_in=(), exact_all=False, level2=True, P=None):
    P = P or Plane(q)
    N = P.N
    pid = {}
    cnt = N
    for a, b in itertools.combinations(range(N), 2):
        pid[a, b] = cnt
        cnt += 1
    nv = cnt

    def Z(a, b):
        if a == b:
            return a
        return pid[(a, b) if a < b else (b, a)]

    rows = []  # (dict var->coef, lo, hi)

    def add(d_, lo, hi):
        rows.append((d_, lo, hi))

    def lin(terms):  # terms: list of (coef, var) with constant handled separately
        out = {}
        for c, v in terms:
            out[v] = out.get(v, 0) + c
        return out

    # linear forms are pairs (const, {point: coef})
    def prod(f, g):
        c0, A = f
        d0, B = g
        out = {}
        const = c0 * d0
        for a, ca in A.items():
            out[a] = out.get(a, 0) + ca * d0
        for b, cb in B.items():
            out[b] = out.get(b, 0) + cb * c0
        for a, ca in A.items():
            for b, cb in B.items():
                v = Z(a, b)
                out[v] = out.get(v, 0) + ca * cb
        return const, out

    def ge0(form):  # const + sum >= 0
        c, D = form
        add(D, -c, highspy.kHighsInf)

    def eq0(form):
        c, D = form
        add(D, -c, -c)

    O = centres[0]
    exact = set()
    for c in centres:
        exact.update(P.through[c])
    if exact_all:
        exact = set(range(N))
    load = lambda j: (0, {a: 1 for a in P.L[j]})
    ineqs = []
    for j in sorted(exact):
        ineqs.append((-1, {a: 1 for a in P.L[j]}))
        ineqs.append((4, {a: -1 for a in P.L[j]}))
    eqs = [(0, {O: 1})] + [(-2, {a: 1 for a in P.L[j]}) for j in P.through[O]] + [(-1, {u: 1}) for u in units_in]
    boxes = []
    for a in range(N):
        boxes.append((0, {a: 1}))
        boxes.append((1, {a: -1}))
    # McCormick
    for a, b in itertools.combinations(range(N), 2):
        v = pid[a, b]
        add({v: 1, a: -1}, -highspy.kHighsInf, 0)
        add({v: 1, b: -1}, -highspy.kHighsInf, 0)
        add({v: 1, a: -1, b: -1}, -1, highspy.kHighsInf)
    for g in ineqs:
        ge0(g)
        for bx in boxes:
            ge0(prod(g, bx))
    if level2:
        for g, h in itertools.combinations_with_replacement(ineqs, 2):
            ge0(prod(g, h))
    for e in eqs:
        eq0(e)
        for a in range(N):
            eq0(prod(e, (0, {a: 1})))
    far = [j for j in range(N) if j not in exact]
    if d >= 1 and far:
        for i in range(N):
            FP = [j for j in P.through[i] if j not in exact]
            if not FP:
                continue
            # sum (n-1) >= 0, sum (4-n) >= 0
            ge0((-len(FP), {a: 1 for j in FP for a in P.L[j]}) if True else None)
            f2 = {}
            for j in FP:
                for a in P.L[j]:
                    f2[a] = f2.get(a, 0) - 1
            ge0((4 * len(FP), f2))
            if d >= 2:
                # sum (n-1)(4-n) = sum -n^2 + 5n - 4
                acc = {}
                for j in FP:
                    c, D = prod(load(j), load(j))
                    for v, cv in D.items():
                        acc[v] = acc.get(v, 0) - cv
                    for a in P.L[j]:
                        acc[a] = acc.get(a, 0) + 5
                ge0((-4 * len(FP), acc))
    return nv, rows, P, exact


def solve_lp(nv, rows, time_limit=600):
    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    h.setOptionValue("threads", 1)
    h.setOptionValue("time_limit", float(time_limit))
    inf = highspy.kHighsInf
    lp = highspy.HighsLp()
    lp.num_col_ = nv
    lp.num_row_ = len(rows)
    lp.col_cost_ = np.zeros(nv)
    lp.col_lower_ = np.zeros(nv)
    lp.col_upper_ = np.ones(nv)
    starts, idx, val = [0], [], []
    lo, hi = [], []
    for D, l, u in rows:
        for v, c in D.items():
            if c:
                idx.append(v)
                val.append(float(c))
        starts.append(len(idx))
        lo.append(l)
        hi.append(u)
    lp.row_lower_ = np.array(lo, dtype=float)
    lp.row_upper_ = np.array(hi, dtype=float)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kRowwise
    lp.a_matrix_.start_ = np.array(starts, dtype=np.int32)
    lp.a_matrix_.index_ = np.array(idx, dtype=np.int32)
    lp.a_matrix_.value_ = np.array(val)
    h.passModel(lp)
    t = time.time()
    h.run()
    st = h.modelStatusToString(h.getModelStatus())
    sol = h.getSolution()
    return st, time.time() - t, h, sol


if __name__ == "__main__":
    q = int(sys.argv[1])
    P = Plane(q)
    O, A, B = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)], P.idx[(1, 0, 0)]
    C1 = P.idx[(1, 1, 1)]
    configs = {"k1": [O], "k2": [O, A], "k3": [O, A, B], "k4": [O, A, B, C1]}
    for name in sys.argv[2].split(","):
        if name == "exact":
            nv, rows, P, ex = build_lp(q, [O], 2, exact_all=True, P=P)
        else:
            d = int(sys.argv[3]) if len(sys.argv) > 3 else 2
            nv, rows, P, ex = build_lp(q, configs[name], d, P=P)
        st, t, h, sol = solve_lp(nv, rows)
        r = {"q": q, "config": name, "vars": nv, "rows": len(rows), "status": st, "sec": round(t, 1)}
        if st == "Optimal":
            x = sol.col_value[:P.N]
            r["x_min_max"] = [round(min(x), 4), round(max(x), 4)]
            r["s"] = round(sum(x), 4)
        print(json.dumps(r), flush=True)
