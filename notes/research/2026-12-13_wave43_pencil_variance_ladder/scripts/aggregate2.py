"""Per-pencil-line refinement of aggregate.py (integer model).

Adds, for every line M_i through O (load k_i), integer unknowns
  x[i,t,b]  points P of M_i - O with [P in S] = t and off-pencil load profile b,
  z[i,j]    load-j lines not through O meeting M_i in a point of S,
with  sum_b x[i,1,b] = k_i - sigma,  sum_b x[i,0,b] = q - k_i + sigma,
      sum_b b_j x[i,1,b] = z[i,j],   sum_b b_j x[i,0,b] = Y_j - z[i,j],  Y_j = #load-j off lines,
      sum_{i in class k} z[i,j] = sum_{|c|=j} y[c] c_k,
together with all class-level constraints (N), (P) of aggregate.py (on y).
Each line's equations are the exact "every off-line meets M_i once" counts; integrality makes the
per-point mod-3 congruence (b_2 + 2 b_3 = s + q t - k - q - 3 b_4) act line by line.
The output integer solution is re-checked in exact integer arithmetic.
"""
import itertools, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def solve(q, sigma, a, C=4, integral=True, tl=300):
    s = sum((k + 1) * a[k] for k in range(C)) - q * sigma
    K = [k for k in range(1, C + 1) if a[k - 1] > 0]
    ys = [dict(zip(K, c)) for c in itertools.product(*[range(min(a[k - 1], C) + 1) for k in K]) if 1 <= sum(c) <= C]
    lines = [k for k in range(1, C + 1) for _ in range(a[k - 1])]
    prof = {}
    for t in (0, 1):
        for k in K:
            target = s + q * t - k
            prof[(k, t)] = [b for b in itertools.product(range(q + 1), repeat=C)
                            if sum(b) == q and sum((j + 1) * b[j] for j in range(C)) == target]
    var = []
    for i, c in enumerate(ys): var.append(('y', i))
    for i, k in enumerate(lines):
        for t in (0, 1):
            if (k - sigma if t else q - k + sigma) > 0:
                for b in prof[(k, t)]: var.append(('x', i, t, b))
        for j in range(1, C + 1): var.append(('z', i, j))
    idx = {v: n for n, v in enumerate(var)}
    nv = len(var)
    rows, rhs = [], []
    def add(d, v):
        r = np.zeros(nv)
        for key, coef in d.items(): r[idx[key]] += coef
        rows.append(r); rhs.append(v)
    add({('y', i): 1 for i in range(len(ys))}, q * q)
    for i, k in enumerate(lines):
        for t in (0, 1):
            n = k - sigma if t else q - k + sigma
            xv = [v for v in var if v[0] == 'x' and v[1] == i and v[2] == t]
            if n == 0: continue
            add({v: 1 for v in xv}, n)
            for j in range(1, C + 1):
                d = {v: v[3][j - 1] for v in xv}
                if t == 1:
                    d[('z', i, j)] = d.get(('z', i, j), 0) - 1
                else:
                    d[('z', i, j)] = 1
                    for yi, c in enumerate(ys):
                        if sum(c.values()) == j: d[('y', yi)] = d.get(('y', yi), 0) - 1
                add(d, 0)
        if k - sigma == 0:
            for j in range(1, C + 1): add({('z', i, j): 1}, 0)
    for k in K:
        for j in range(1, C + 1):
            d = {('z', i, j): 1 for i, kk in enumerate(lines) if kk == k}
            for yi, c in enumerate(ys):
                if sum(c.values()) == j: d[('y', yi)] = d.get(('y', yi), 0) - c[k]
            add(d, 0)
    # class-level pair counts (as aggregate.py)
    cls = []
    for k in K:
        for t in (0, 1):
            n = a[k - 1] * (k - sigma) if t else a[k - 1] * (q - k + sigma)
            if n > 0: cls.append((k, t, n))
    m = lambda c, k, t: c[k] if t else a[k - 1] - c[k]
    for u in range(len(cls)):
        for v in range(u, len(cls)):
            (k, t, n), (k2, t2, n2) = cls[u], cls[v]
            d = {('y', yi): m(c, k, t) * m(c, k2, t2) - (m(c, k, t) if u == v else 0) for yi, c in enumerate(ys)}
            per, per2 = n // a[k - 1], n2 // a[k2 - 1]
            r = n * n - a[k - 1] * per * per if u == v else (n * n2 - a[k - 1] * per * per2 if k == k2 else n * n2)
            add(d, r)
    A = np.array(rows); b = np.array(rhs, dtype=float)
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A, b, b), integrality=np.ones(nv) if integral else np.zeros(nv),
               bounds=Bounds(0, np.inf), options=dict(time_limit=tl))
    out = 'infeasible' if res.status == 2 else ('feasible' if res.status == 0 else 'status%d' % res.status)
    if res.status == 0 and integral:
        xr = np.round(res.x).astype(np.int64)
        Ai = np.round(A).astype(np.int64)
        assert (Ai @ xr == np.round(b).astype(np.int64)).all() and (xr >= 0).all(), 'exact recheck failed'
        out += '(exact-checked)'
        sol = {var[n]: int(xr[n]) for n in range(nv) if xr[n]}
        return out, sol, ys
    return out, None, ys


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    for integ in (False, True):
        out, sol, ys = solve(q, sigma, a, integral=integ)
        print(q, sigma, a, 'ILP' if integ else 'LP', out)
    if sol and len(sys.argv) > 4:
        for k, v in sorted(sol.items(), key=str): print('  ', k, v)
