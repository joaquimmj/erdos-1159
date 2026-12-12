"""Local-profile LP for cap-4 sets (14_DEEP_DIVES §1.4, A03), exact certification.

Model for given (q, s):
  S-profile  pi = (a1..a4) >= 0 integer, sum = q+1, a2+2a3+3a4 = s-1
  out-profile sg = (a1..a4) >= 0 integer, sum = q+1, a2+2a3+3a4 = s-q-1
  variables x_pi, y_sg >= 0, t_1..t_4 >= 0
  base rows:
    sum x = s ; sum y = N-s
    sum a_i x = i t_i ; sum a_i y = (q+1-i) t_i          (i=1..4)
    sum t = N ; sum i t = s(q+1) ; sum i(i-1) t = s(s-1)
  pair rows (LP2, t fixed to an integer vector):           (two distinct lines meet in exactly one point)
    sum_P a_i a_j = t_i t_j (i<j) ; sum_P C(a_i,2) = C(t_i,2)
"""
from fractions import Fraction as F
import numpy as np, math, sys, itertools
from scipy.optimize import linprog

def profiles(q, r):
    """integer (a1..a4)>=0, sum q+1, a2+2a3+3a4 = r"""
    out = []
    if r < 0: return out
    for a4 in range(r // 3 + 1):
        for a3 in range((r - 3 * a4) // 2 + 1):
            a2 = r - 3 * a4 - 2 * a3
            a1 = q + 1 - a2 - a3 - a4
            if a1 >= 0: out.append((a1, a2, a3, a4))
    return out

def window(q):
    N = q * q + q + 1
    return [s for s in range(1, N + 1) if s * s - (4 * q + 5) * s + 4 * N <= 0]

def t_from(q, s, t2):
    """solve identities for (t1,t3,t4) given t2 (exact)."""
    N = q * q + q + 1
    # t1+t3+t4 = N-t2 ; t1+3t3+4t4 = s(q+1)-2t2 ; 6t3+12t4 = s(s-1)-2t2
    # subtract: 2t3+3t4 = s(q+1)-N-t2 ; t3+2t4 = (s(s-1)-2t2)/6
    A = F(s * (q + 1) - N - t2); B = F(s * (s - 1) - 2 * t2, 6)
    t4 = A - 2 * B  # 2t3+3t4 - 2(t3+2t4) = -t4  -> t4 = 2B - A
    t4 = 2 * B - A
    t3 = B - 2 * t4
    t1 = N - t2 - t3 - t4
    return (t1, F(t2), t3, t4)

def build(q, s, tfix=None, pairs=False):
    """Return (A rows as list of lists of Fractions-able ints, b, colnames). If tfix given, t are constants."""
    N = q * q + q + 1
    PS = profiles(q, s - 1); PO = profiles(q, s - q - 1)
    cols = [('S', p) for p in PS] + [('O', p) for p in PO]
    if tfix is None: cols += [('t', i) for i in range(1, 5)]
    rows = []; b = []
    def addrow(coef, rhs): rows.append(coef); b.append(F(rhs))
    nC = len(cols)
    # sum x = s
    addrow([1 if c[0] == 'S' else 0 for c in cols], s)
    addrow([1 if c[0] == 'O' else 0 for c in cols], N - s)
    for i in range(1, 5):
        for cls, mult in (('S', i), ('O', q + 1 - i)):
            coef = []
            for c in cols:
                if c[0] == cls: coef.append(c[1][i - 1])
                elif c[0] == 't' and c[1] == i: coef.append(-mult)
                else: coef.append(0)
            if tfix is None: addrow(coef, 0)
            else: addrow(coef, mult * tfix[i - 1])
    if tfix is None:
        for w, rhs in ((lambda i: 1, N), (lambda i: i, s * (q + 1)), (lambda i: i * (i - 1), s * (s - 1))):
            addrow([w(c[1]) if c[0] == 't' else 0 for c in cols], rhs)
    if pairs:
        assert tfix is not None
        for i in range(4):
            for j in range(i, 4):
                if i == j:
                    addrow([c[1][i] * (c[1][i] - 1) // 2 for c in cols], tfix[i] * (tfix[i] - 1) / 2)
                else:
                    addrow([c[1][i] * c[1][j] for c in cols], tfix[i] * tfix[j])
    return rows, b, cols

# ---------- exact linear algebra ----------
def solve_exact(M, rhs):
    """Solve M z = rhs (Fractions), M m x k. Return one solution (free vars=0) or None if inconsistent."""
    m = len(M); k = len(M[0]) if m else 0
    A = [[F(v) for v in M[r]] + [F(rhs[r])] for r in range(m)]
    piv = []; r = 0
    for c in range(k):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        inv = 1 / A[r][c]; A[r] = [v * inv for v in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [vi - f * vr for vi, vr in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == m: break
    for i in range(r, m):
        if A[i][k] != 0: return None
    z = [F(0)] * k
    for i, c in enumerate(piv): z[c] = A[i][k]
    return z

def check_feasible_exact(rows, b, z):
    if any(v < 0 for v in z): return False
    supp = [j for j, v in enumerate(z) if v != 0]
    for r, rhs in zip(rows, b):
        if sum(F(r[j]) * z[j] for j in supp) != rhs: return False
    return True

def check_farkas_exact(rows, b, y):
    """Farkas: y^T A >= 0 on every column (all vars >= 0) and y^T b < 0  => {Az=b, z>=0} empty."""
    m = len(rows)
    L = 1
    for v in y: L = L * v.denominator // math.gcd(L, v.denominator)
    Y = np.array([int(v * L) for v in y], dtype=object)
    A = np.array(rows, dtype=object)          # exact Python ints
    yA = Y.dot(A)
    if any(v < 0 for v in yA): return False
    return sum(y[i] * b[i] for i in range(m)) < 0

def lp_solve(rows, b):
    """Decide feasibility of {Az=b, z>=0}. Return ('feas', z exact) or ('infeas', y exact)."""
    A = np.array(rows, dtype=float); bb = np.array([float(v) for v in b])
    m, n = A.shape
    res = linprog(np.zeros(n), A_eq=A, b_eq=bb, bounds=(0, None), method='highs')
    if res.status == 0:
        z = res.x
        supp = [j for j in range(n) if z[j] > 1e-9]
        # exact on support
        sub = [[rows[i][j] for j in supp] for i in range(m)]
        zs = solve_exact(sub, b)
        if zs is not None:
            full = [F(0)] * n
            for j, v in zip(supp, zs): full[j] = v
            if check_feasible_exact(rows, b, full): return ('feas', full)
        # try crossover-less: vertex via largest entries
        raise RuntimeError('could not certify feasibility exactly')
    # infeasible: dual  max b.y  s.t. A^T y <= 0 ... we want y^T A >= 0, y^T b < 0 -> min b.y s.t. -A^T y <= 0, |y|<=1
    res2 = linprog(bb, A_ub=-A.T, b_ub=np.zeros(n), bounds=[(-1, 1)] * m, method='highs')
    y = res2.x
    # exactify: tight column constraints + tight bounds, solve exactly
    tight = [j for j in range(n) if abs(A[:, j] @ y) < 1e-9]
    eqs = [[rows[i][j] for i in range(m)] for j in tight]; rhs = [0] * len(tight)
    for i in range(m):
        if abs(abs(y[i]) - 1) < 1e-9:
            e = [0] * m; e[i] = 1; eqs.append(e); rhs.append(F(int(round(y[i]))))
    ye = solve_exact(eqs, rhs) if eqs else None
    if ye is not None and check_farkas_exact(rows, b, ye): return ('infeas', ye)
    for den in (1, 2, 6, 12, 60, 10**3, 10**6, 10**9):
        ye = [F(v).limit_denominator(den) for v in y]
        if check_farkas_exact(rows, b, ye): return ('infeas', ye)
    raise RuntimeError('could not certify infeasibility exactly (status %d, %s)' % (res.status, res.message))

# ---------- exact Phase-1 revised simplex (fallback) ----------
def exact_phase1(rows, b):
    """Exact Phase-1 simplex on {Az=b, z>=0}. Returns ('feas', z) or ('infeas', y) with y^T A >= 0, y^T b < 0."""
    m = len(rows); n = len(rows[0])
    A = [[F(v) for v in r] for r in rows]; bb = [F(v) for v in b]
    for i in range(m):
        if bb[i] < 0: A[i] = [-v for v in A[i]]; bb[i] = -bb[i]
    Aint = np.array([[int(v) if v.denominator == 1 else None for v in r] for r in A], dtype=object)
    assert all(v is not None for v in Aint.flat)
    # columns 0..n-1 real, n..n+m-1 artificial
    basis = [n + i for i in range(m)]
    Binv = [[F(int(i == j)) for j in range(m)] for i in range(m)]
    xB = bb[:]
    def col(j):
        if j < n: return [A[i][j] for i in range(m)]
        return [F(int(i == j - n)) for i in range(m)]
    it = 0
    while True:
        it += 1
        cB = [F(1) if j >= n else F(0) for j in basis]
        pi = [sum(cB[k] * Binv[k][i] for k in range(m)) for i in range(m)]
        L = 1
        for v in pi: L = L * v.denominator // math.gcd(L, v.denominator)
        P = np.array([int(v * L) for v in pi], dtype=object)
        red = -P.dot(Aint)          # L * reduced cost of real columns (cost 0)
        inb = set(basis)
        # Bland: first improving column
        enter = next((j for j in range(n) if red[j] < 0 and j not in inb), None)
        if enter is None:
            obj = sum(xB[k] for k in range(m) if basis[k] >= n)
            if obj == 0:
                z = [F(0)] * n
                for k, j in enumerate(basis):
                    if j < n: z[j] = xB[k]
                return ('feas', z, it)
            # y = -pi in original row signs
            y = [-pi[i] for i in range(m)]
            y = [(-v if F(b[i]) < 0 else v) for i, v in enumerate(y)]
            return ('infeas', y, it)
        a = col(enter)
        d = [sum(Binv[k][i] * a[i] for i in range(m) if a[i]) for k in range(m)]
        cand = [(xB[k] / d[k], basis[k], k) for k in range(m) if d[k] > 0]
        _, _, r = min(cand)
        piv = d[r]
        Binv[r] = [v / piv for v in Binv[r]]; xB[r] = xB[r] / piv
        for k in range(m):
            if k != r and d[k] != 0:
                f = d[k]; Binv[k] = [u - f * w for u, w in zip(Binv[k], Binv[r])]; xB[k] -= f * xB[r]
        basis[r] = enter

_lp_solve_fast = lp_solve
def lp_solve(rows, b):
    try:
        return _lp_solve_fast(rows, b)
    except RuntimeError:
        st, cert, it = exact_phase1(rows, b)
        ok = check_feasible_exact(rows, b, cert) if st == 'feas' else check_farkas_exact(rows, b, cert)
        assert ok, 'exact simplex certificate failed verification'
        return (st, cert)
