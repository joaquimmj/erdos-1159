"""Level-1 tracial NPA relaxation of the synchronous (1..C) game on PG(2,q), reduced exactly
to the incidence-type coherent algebra (see memo, Prop. 3).  Variables:
  w[k]      = pseudo-probability that a line carries exactly k points (k=1..C)
  J1[ka,kc] = pseudo-probability, for two lines through O, that O in S and the lines carry ka, kc
  J0[ka,kc] = same with O not in S
Constraints: J >= 0 symmetric, marginals of J match w, Gram matrix PSD (regular representation).
Reports: min t with Lsym + t*I >= 0 (t <= ~0 means feasible) and the feasible range of |S|."""
import sys, json, time
from math import comb
import numpy as np, cvxpy as cp
from typealg import TypeAlgebra

def build(q, C, A=None):
    A = A or TypeAlgebra(q, C)
    if not hasattr(A, 'p'): A.structure()
    R = len(A.T)
    w = cp.Variable(C, nonneg=True)
    J1 = cp.Variable((C, C), symmetric=True)
    J0 = cp.Variable((C, C), symmetric=True)
    cons = [J1 >= 0, J0 >= 0, cp.sum(w) == 1]
    for ka in range(1, C + 1):
        cons.append(cp.sum(J1[ka - 1, :]) == w[ka - 1] * ka / (q + 1))
        cons.append(cp.sum(J0[ka - 1, :]) == w[ka - 1] * (q + 1 - ka) / (q + 1))
        if ka > q:
            cons.append(J0[ka - 1, :] == 0)
    # coefficient matrices
    terms = []
    def unit(t):
        m = np.zeros(R); m[A.idx[t]] = 1.0; return m
    expr = 0
    # congruence by F = sum_k sqrt(C(q+1,k)) * (fibre-k identity), an invertible element of the algebra:
    cf = {k: comb(q + 1, k) ** 0.5 for k in range(1, C + 1)}
    def unit(t):
        m = np.zeros(R); m[A.idx[t]] = cf[t[1]] * cf[t[2]]; return m
    for k in range(1, C + 1):
        expr = expr + w[k - 1] * (A.sym_left(unit(('s', k, k, k))) / comb(q + 1, k))
    for ka in range(1, C + 1):
        for kc in range(1, C + 1):
            t1 = ('d', ka, kc, 1, 1)
            expr = expr + J1[ka - 1, kc - 1] * (A.sym_left(unit(t1)) / (comb(q, ka - 1) * comb(q, kc - 1)))
            t0 = ('d', ka, kc, 0, 0)
            if t0 in A.idx:
                expr = expr + J0[ka - 1, kc - 1] * (A.sym_left(unit(t0)) / (comb(q, ka) * comb(q, kc)))
    expr = (expr + expr.T) / 2
    size = (q * q + q + 1) * sum(k * w[k - 1] for k in range(1, C + 1)) / (q + 1)
    return A, w, J0, J1, cons, expr, size

def run(q, C, solver='CLARABEL'):
    t0 = time.time()
    A, w, J0, J1, cons, Lsym, size = build(q, C)
    R = Lsym.shape[0]
    t = cp.Variable()
    prob = cp.Problem(cp.Minimize(t), cons + [Lsym + t * np.eye(R) >> 0, t >= -1])
    prob.solve(solver=solver)
    tmin = t.value
    res = {'q': q, 'C': C, 'types': R, 'tmin': float(tmin), 'w_at_tmin': w.value.round(5).tolist()}
    # scale reference: largest eigenvalue at the solution
    res['lam_max'] = float(np.linalg.eigvalsh(Lsym.value).max())
    if tmin < 1e-7 * max(1, res['lam_max']):
        lo = cp.Problem(cp.Minimize(size), cons + [Lsym >> 0]); lo.solve(solver=solver)
        hi = cp.Problem(cp.Maximize(size), cons + [Lsym >> 0]); hi.solve(solver=solver)
        res['size_range'] = [float(lo.value), float(hi.value)]
        res['status'] = [lo.status, hi.status]
    disc = (C * q + C + 1) ** 2 / 4 - C * (q * q + q + 1)
    res['moment_window'] = None if disc < 0 else [(C * q + C + 1) / 2 - disc ** 0.5, (C * q + C + 1) / 2 + disc ** 0.5]
    res['sec'] = round(time.time() - t0, 1)
    return res

if __name__ == '__main__':
    q, C = int(sys.argv[1]), int(sys.argv[2])
    r = run(q, C)
    print(json.dumps(r))
