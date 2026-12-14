"""Leading-order load profiles (pi_1..pi_C) of a (1..C)-set of size alpha*p, p -> infinity:
   sum pi = 1, sum y pi = alpha, sum y(y-1) pi = alpha^2  (incidence moments), and the family NC_t
   of deficit.md Theorem A (1) (external notes, research/alteration, bf806bc):
       sum_{y<t} pi_y (t-y)(t-y+1) >= min(1, (2t/(2t+1)) (t+1/2-alpha)_+)^2,   t = 1..C+1.
For each C: the alpha-range allowed by the moments, by moments + NC, and the minimum tangent density
pi_1 over the allowed profiles (0 means: the inequalities do not force tangents).
Also: NC slacks of the 'random blocker' profile (Poisson(alpha) conditioned on 1 <= y <= C, tilted to
match the two moments is not attempted; plain conditioning is reported with its moment defects).
"""
import json, math
import numpy as np
from scipy.optimize import linprog


def solve(C, a, nc=True, obj=None):
    ys = np.arange(1, C + 1)
    Aeq = np.array([np.ones(C), ys, ys * (ys - 1)], dtype=float)
    beq = np.array([1.0, a, a * a])
    Aub, bub = [], []
    if nc:
        for t in range(1, C + 2):
            rhs = min(1.0, (2 * t / (2 * t + 1)) * max(t + 0.5 - a, 0.0)) ** 2
            d = np.maximum(t - ys, 0)
            Aub.append(-(d * (d + 1)).astype(float)); bub.append(-rhs)
    c = np.zeros(C) if obj is None else obj
    r = linprog(c, A_ub=np.array(Aub) if Aub else None, b_ub=np.array(bub) if bub else None,
                A_eq=Aeq, b_eq=beq, bounds=[(0, 1)] * C, method='highs')
    return r


rows = []
for C in range(4, 13):
    grid = np.round(np.arange(1.0, C + 1e-9, 0.01), 2)
    mom = [a for a in grid if solve(C, a, nc=False).status == 0]
    ncf = [a for a in grid if solve(C, a, nc=True).status == 0]
    e1 = np.zeros(C); e1[0] = 1.0
    zero_tan = []
    for a in ncf:
        r = solve(C, a, nc=True, obj=e1)
        if r.status == 0 and r.fun < 1e-9:
            zero_tan.append(a)
    rows.append(dict(C=C, moments=[float(min(mom)), float(max(mom))] if mom else None,
                     moments_NC=[float(min(ncf)), float(max(ncf))] if ncf else None,
                     n_excluded_by_NC=len(mom) - len(ncf),
                     tangent_free_allowed=[float(min(zero_tan)), float(max(zero_tan))] if zero_tan else None))
    print(rows[-1])

# NC slack of a Poisson-like profile: exponential tilt q_y ~ exp(-lam) lam^y / y! * exp(th*y^2) on 1..C,
# with (lam, th) fitted to mean alpha and E y(y-1) = alpha^2.
from scipy.optimize import fsolve
tab = []
for C, a in [(5, 2.5), (6, 3.0), (7, 3.5), (8, 3.8), (9, 4.2), (10, 4.9), (12, 6.0)]:
    ys = np.arange(1, C + 1)
    lf = np.array([math.lgamma(y + 1) for y in ys])

    def prof(v):
        w = ys * v[0] - lf + v[1] * ys * ys
        w = np.exp(w - w.max())
        return w / w.sum()

    def eqs(v):
        q = prof(v)
        return [q @ ys - a, q @ (ys * (ys - 1)) - a * a]

    v, info, ier, msg = fsolve(eqs, [math.log(a), 0.0], full_output=True)
    q = prof(v)
    sl = []
    for t in range(2, C + 2):
        d = np.maximum(t - ys, 0)
        lhs = float(q @ (d * (d + 1)))
        rhs = min(1.0, (2 * t / (2 * t + 1)) * max(t + 0.5 - a, 0.0)) ** 2
        sl.append((t, round(lhs, 3), round(rhs, 3)))
    tab.append(dict(C=C, alpha=a, fit_ok=bool(ier == 1), pi=[round(float(x), 4) for x in q], NC=sl))
    print(tab[-1])
json.dump(dict(ranges=rows, tilted_poisson=tab), open('out/profile_lp.json', 'w'), indent=1)

# minimum tangent density pi_1 allowed by moments + NC, per C, over alpha
mins = []
for C in range(5, 9):
    e1 = np.zeros(C); e1[0] = 1.0
    best = None
    for a in np.round(np.arange(1.5, C, 0.01), 2):
        r = solve(C, a, nc=True, obj=e1)
        if r.status == 0 and (best is None or r.fun < best[1]):
            best = (float(a), float(r.fun))
    mins.append(dict(C=C, alpha_at_min=best[0], min_pi1=round(best[1], 4)))
    print(mins[-1])
d = json.load(open('out/profile_lp.json')); d['min_pi1'] = mins
json.dump(d, open('out/profile_lp.json', 'w'), indent=1)

# coarse check for larger C: is every alpha in [1.5, alpha_plus) feasible for moments + NC?
big = []
for C in list(range(13, 41, 3)) + [60, 100]:
    ap = (C + math.sqrt(C * C - 4 * C)) / 2
    grid = np.arange(1.5, ap - 1e-6, 0.05)
    bad = [float(round(a, 2)) for a in grid if solve(C, a, nc=True).status != 0]
    big.append(dict(C=C, alpha_plus=round(ap, 3), grid_points=len(grid), infeasible=bad))
    print(big[-1])
d = json.load(open('out/profile_lp.json')); d['large_C'] = big
json.dump(d, open('out/profile_lp.json', 'w'), indent=1)
