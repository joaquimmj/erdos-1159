"""Counting relaxation of the profile problem ("type-count model" relative to O).

Unknowns (nonnegative):
  y[c]      number of lines not through O whose S-points are distributed over the load
            classes of the pencil of O as c = (c_1..c_4) (c_k S-points on load-k pencil lines);
            load j = sum c in 1..4, 0 <= c_k <= a_k.
  x[k,t,b]  number of points P != O on a load-k pencil line with [P in S] = t whose q
            off-pencil lines have load profile b = (b_1..b_4), sum b = q,
            sum_j j b_j = s + q t - k.
Constraints (all exact double counts in any projective plane of order q):
  (N)  sum_c y = q^2;  sum_b x[k,t,b] = a_k (k - sigma) for t = 1, a_k (q - k + sigma) for t = 0.
  (I)  sum_b b_j x[k,t,b] = sum_{c: |c| = j} y[c] m_{k,t}(c),  m_{k,1} = c_k, m_{k,0} = a_k - c_k.
  (P)  pairs of points on distinct pencil lines span exactly one off-pencil line:
       for classes (k,t), (k',t'):  sum_c y[c] m_{k,t}(c) m_{k',t'}(c) - [same] sum_c y m_{k,t}(c)
       = (#pairs of such points on distinct pencil lines).
Mode 'lp': all real; 'ilp': all integer; 'ilp_y': only y integer; 'ilp_x': only x integer;
'mod3': real x, y plus, for each class, the per-point congruence aggregated with integer slack
(see memo).  Returns 'feasible' / 'infeasible'.
"""
import itertools, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def model(q, sigma, a, C=4, mode='ilp', extra_mod3=False):
    s = sum((k + 1) * a[k] for k in range(C)) - q * sigma
    K = [k for k in range(1, C + 1) if a[k - 1] > 0]
    ys = []
    for c in itertools.product(*[range(min(a[k - 1], C) + 1) for k in K]):
        if 1 <= sum(c) <= C:
            ys.append(dict(zip(K, c)))
    cls = []
    for k in K:
        for t in (0, 1):
            n = a[k - 1] * (k - sigma) if t else a[k - 1] * (q - k + sigma)
            if n > 0:
                cls.append((k, t, n))
    xs = []
    for (k, t, n) in cls:
        target = s + q * t - k
        for b in itertools.product(range(q + 1), repeat=C):
            if sum(b) == q and sum((j + 1) * b[j] for j in range(C)) == target:
                if t == 1 and b[0] > 0 and False:
                    pass
                xs.append((k, t, b))
    ny, nx = len(ys), len(xs)
    nv = ny + nx
    rows, lo, hi = [], [], []

    def add(row, v):
        rows.append(row); lo.append(v); hi.append(v)

    def m(c, k, t):
        return c[k] if t else a[k - 1] - c[k]
    r = np.zeros(nv); r[:ny] = 1; add(r, q * q)
    for (k, t, n) in cls:
        r = np.zeros(nv)
        for i, (kk, tt, b) in enumerate(xs):
            if (kk, tt) == (k, t):
                r[ny + i] = 1
        add(r, n)
        for j in range(1, C + 1):
            r = np.zeros(nv)
            for i, (kk, tt, b) in enumerate(xs):
                if (kk, tt) == (k, t):
                    r[ny + i] = b[j - 1]
            for i, c in enumerate(ys):
                if sum(c.values()) == j:
                    r[i] -= m(c, k, t)
            add(r, 0)
    # pairs
    for u in range(len(cls)):
        for v in range(u, len(cls)):
            (k, t, n), (k2, t2, n2) = cls[u], cls[v]
            r = np.zeros(nv)
            for i, c in enumerate(ys):
                r[i] = m(c, k, t) * m(c, k2, t2) - (m(c, k, t) if u == v else 0)
            # points per pencil line in class (k,t)
            per = n // a[k - 1]
            per2 = n2 // a[k2 - 1]
            if u == v:
                rhs = n * n - a[k - 1] * per * per     # ordered pairs on distinct pencil lines
            elif k == k2:
                rhs = n * n2 - a[k - 1] * per * per2
            else:
                rhs = n * n2
            add(r, rhs)
    A = np.array(rows)
    integ = np.zeros(nv)
    if mode == 'ilp':
        integ[:] = 1
    elif mode == 'ilp_y':
        integ[:ny] = 1
    elif mode == 'ilp_x':
        integ[ny:] = 1
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A, lo, hi), integrality=integ,
               bounds=Bounds(0, np.inf), options=dict(time_limit=600, presolve=True))
    return res, ys, xs, cls


def verdict(res):
    if res.status == 0:
        return 'feasible'
    if res.status == 2:
        return 'infeasible'
    return 'status%d:%s' % (res.status, res.message)


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    for mode in sys.argv[4].split(','):
        res, ys, xs, cls = model(q, sigma, a, mode=mode)
        print(q, sigma, a, mode, verdict(res), 'ny=%d nx=%d' % (len(ys), len(xs)))
