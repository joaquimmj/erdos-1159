"""Hole-leaving line covers of the complement of S (Theorem R of memo.md).
kappa_z(S) = min #lines, none through z, covering every point outside S.
Any optimal L misses a set Z_L with z in Z_L subset S.  For prime q we also check the
isotropy bound H_{Z_L}(k) <= |Z_L|/2, k = floor((2q-2-l)/2) (Prop. C) and report e = least
degree of a curve through Z_L."""
import itertools

def kappa_z(PL, S, z, restrict=None, tl=20.0):
    """HiGHS MILP (scipy.optimize.milp).  Returns (L, lower bound, status)."""
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix
    Ss = set(S)
    allowed = [li for li in range(PL.N) if z not in PL.lines[li] and (restrict is None or li in restrict)]
    col = {li: j for j, li in enumerate(allowed)}
    rows = [X for X in range(PL.N) if X not in Ss]
    A = lil_matrix((len(rows), len(allowed)))
    for r, X in enumerate(rows):
        c = [col[li] for li in PL.through[X] if li in col]
        if not c:
            return None, None, 'INFEASIBLE'
        for j in c:
            A[r, j] = 1
    res = milp(np.ones(len(allowed)), constraints=LinearConstraint(A.tocsr(), lb=np.ones(len(rows)), ub=np.inf),
               integrality=np.ones(len(allowed)), bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    if res.x is None:
        return None, None, 'NOSOL'
    L = [allowed[j] for j in range(len(allowed)) if res.x[j] > 0.5]
    lb = getattr(res, 'mip_dual_bound', None)
    lb = len(L) if res.status == 0 else (int(np.ceil(lb - 1e-6)) if lb is not None else -1)
    return L, lb, ('OPTIMAL' if res.status == 0 else 'TIMELIMIT')

def uncovered(PL, L):
    cov = set()
    for li in L:
        cov.update(PL.lines[li])
    return [i for i in range(PL.N) if i not in cov]

def rank_mod_p(rows, p):
    rows = [r[:] for r in rows]
    rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(rows)) if rows[r][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [a * inv % p for a in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][c] % p:
                f = rows[r][c]
                rows[r] = [(a - f * b) % p for a, b in zip(rows[r], rows[rk])]
        rk += 1
    return rk

def hilbert(PL, Z, j):
    p = PL.p
    mons = [(a, b, j - a - b) for a in range(j + 1) for b in range(j + 1 - a)]
    # rows = monomials, columns = points  (rank = H_Z(j))
    M = [[pow(PL.P[P][0], a, p) * pow(PL.P[P][1], b, p) * pow(PL.P[P][2], c, p) % p for P in Z] for (a, b, c) in mons]
    if not Z:
        return 0
    return rank_mod_p(M, p)

def min_curve_degree(PL, Z):
    j = 0
    while True:
        if hilbert(PL, Z, j) < (j + 1) * (j + 2) // 2:
            return j
        j += 1
