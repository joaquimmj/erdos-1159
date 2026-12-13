"""Two-point counting model ("pair-of-points pencil profiles") for a (1..4)-set with a prescribed
pencil profile (sigma, a) at O, relative to a second point O' on a line OO' of load k0, [O' in S] = sigma'.

Exact (incidence-level) part: the q x q grid of points off OO', rows = lines through O other than OO',
columns = lines through O' other than OO'.  X[i][j] = [M_i cap M'_j in S].
  row sums     = k_i - sigma            (row loads = profile at O minus one k0, sorted)
  column sums  = k'_j - sigma'          (k'_j in 1..4 free, nonincreasing: column labels are arbitrary)
  sum_j k'_j + k0 = s + q sigma'        (pencil identity at O')
  points R_1..R_{q-1} of OO' - {O,O'}: r_m in {0,1}, sigma + sigma' + sum r_m = k0.
Aggregated part (far lines = lines through neither O nor O'; q^2 - q of them; each meets every row and
every column once, and OO' in exactly one R_m):
  Y[l][rho] = number of far lines of load l whose OO'-point is in S (rho = 1) or not (rho = 0).
  per grid point (i,j): b_ijl = number of far lines of load l through it; sum_l b = q-1,
      sum_l l b_ijl = s + q X_ij - k_i - k'_j                (exact per-point identity, incidence level)
  per R_m: c_ml, sum_l c = q, sum_l l c_ml = s + q r_m - k0.
  per row i and per column j and per l:  sum b_ijl = Y_l := Y[l][0] + Y[l][1]
  sum_m c_ml = Y_l,  sum_m r_m c_ml = Y[l][1],  sum_{ij} X_ij b_ijl = l Y_l - Y[l][1]
  second moments: #pairs of S grid points in distinct rows and columns = sum_l (Y[l][0] C(l,2) + Y[l][1] C(l-1,2));
                  (#S grid points)(#S points R_m) = sum_l Y[l][1] (l-1).
Every real (1..4)-set gives a feasible point for EVERY choice of O' != O, so infeasibility of one
O'-type that must exist (a line of load k0 through O; sigma' = 1 needs k0 - sigma >= 1) refutes the profile.

usage: python3 twopoint.py q sigma a1,a2,a3,a4 [timelimit]   (tries every existing O'-type)
"""
import sys, time
from ortools.sat.python import cp_model


def C2(n):
    return n * (n - 1) // 2


def model(q, sigma, a, k0, sp, tl=60, extra=None):
    s = sum((k + 1) * a[k] for k in range(4)) - q * sigma
    loads = sorted([k for k in range(1, 5) for _ in range(a[k - 1])], reverse=True)
    loads.remove(k0)
    rows = loads                       # q row loads
    m = cp_model.CpModel()
    X = [[m.NewBoolVar('x%d_%d' % (i, j)) for j in range(q)] for i in range(q)]
    kc = [m.NewIntVar(1, 4, 'kc%d' % j) for j in range(q)]
    oh = [[m.NewBoolVar('oh%d_%d' % (j, l)) for l in range(1, 5)] for j in range(q)]
    for j in range(q):
        m.AddExactlyOne(oh[j])
        m.Add(kc[j] == sum(l * oh[j][l - 1] for l in range(1, 5)))
        if j + 1 < q:
            m.Add(kc[j] >= kc[j + 1])
    m.Add(sum(kc) + k0 == s + q * sp)
    for i in range(q):
        m.Add(sum(X[i]) == rows[i] - sigma)
    for j in range(q):
        m.Add(sum(X[i][j] for i in range(q)) == kc[j] - sp)
    r = [m.NewBoolVar('r%d' % t) for t in range(q - 1)]
    m.Add(sigma + sp + sum(r) == k0)
    nR = k0 - sigma - sp
    if nR < 0 or nR > q - 1:
        return 'impossible-type', None
    msz = s - sigma - sp - nR          # S points in the grid
    Y = {(l, rho): m.NewIntVar(0, q * q, 'Y%d_%d' % (l, rho)) for l in range(1, 5) for rho in (0, 1)}
    Yl = {l: Y[(l, 0)] + Y[(l, 1)] for l in range(1, 5)}
    m.Add(sum(Y.values()) == q * q - q)
    B = [[[m.NewIntVar(0, q - 1, 'b%d_%d_%d' % (i, j, l)) for l in range(1, 5)] for j in range(q)] for i in range(q)]
    E = [[[m.NewIntVar(0, q - 1, 'e%d_%d_%d' % (i, j, l)) for l in range(1, 5)] for j in range(q)] for i in range(q)]
    for i in range(q):
        for j in range(q):
            m.Add(sum(B[i][j]) == q - 1)
            m.Add(sum(l * B[i][j][l - 1] for l in range(1, 5)) == s + q * X[i][j] - rows[i] - kc[j])
            for l in range(1, 5):
                # E = X * B
                m.Add(E[i][j][l - 1] == B[i][j][l - 1]).OnlyEnforceIf(X[i][j])
                m.Add(E[i][j][l - 1] == 0).OnlyEnforceIf(X[i][j].Not())
    for l in range(1, 5):
        for i in range(q):
            m.Add(sum(B[i][j][l - 1] for j in range(q)) == Yl[l])
        for j in range(q):
            m.Add(sum(B[i][j][l - 1] for i in range(q)) == Yl[l])
        m.Add(sum(E[i][j][l - 1] for i in range(q) for j in range(q)) == l * Yl[l] - Y[(l, 1)])
    Cm = [[m.NewIntVar(0, q, 'c%d_%d' % (t, l)) for l in range(1, 5)] for t in range(q - 1)]
    Dm = [[m.NewIntVar(0, q, 'd%d_%d' % (t, l)) for l in range(1, 5)] for t in range(q - 1)]
    for t in range(q - 1):
        m.Add(sum(Cm[t]) == q)
        m.Add(sum(l * Cm[t][l - 1] for l in range(1, 5)) == s + q * r[t] - k0)
        for l in range(1, 5):
            m.Add(Dm[t][l - 1] == Cm[t][l - 1]).OnlyEnforceIf(r[t])
            m.Add(Dm[t][l - 1] == 0).OnlyEnforceIf(r[t].Not())
    for l in range(1, 5):
        m.Add(sum(Cm[t][l - 1] for t in range(q - 1)) == Yl[l])
        m.Add(sum(Dm[t][l - 1] for t in range(q - 1)) == Y[(l, 1)])
    # second moments
    colpairs = sum(sum(C2(l - sp) * oh[j][l - 1] for l in range(1, 5)) for j in range(q))
    rowpairs = sum(C2(k - sigma) for k in rows)
    m.Add(C2(msz) - rowpairs - colpairs == sum(Y[(l, 0)] * C2(l) + Y[(l, 1)] * C2(l - 1) for l in range(1, 5)))
    m.Add(msz * nR == sum(Y[(l, 1)] * (l - 1) for l in range(1, 5)))
    if extra:
        extra(m, locals())
    sv = cp_model.CpSolver()
    sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = tl
    st = sv.Solve(m)
    name = sv.StatusName(st)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = dict(X=[[sv.Value(X[i][j]) for j in range(q)] for i in range(q)],
                   kc=[sv.Value(v) for v in kc], r=[sv.Value(v) for v in r],
                   Y={k: sv.Value(v) for k, v in Y.items()}, rows=rows,
                   B=[[[sv.Value(B[i][j][l]) for l in range(4)] for j in range(q)] for i in range(q)],
                   Cm=[[sv.Value(Cm[t][l]) for l in range(4)] for t in range(q - 1)])
        verify(q, sigma, a, k0, sp, s, sol)
    return name, sol


def verify(q, sigma, a, k0, sp, s, sol):
    """Independent integer re-check of every constraint of the model."""
    X, kc, r, Y, rows, B, Cm = (sol[k] for k in ('X', 'kc', 'r', 'Y', 'rows', 'B', 'Cm'))
    Yl = {l: Y[(l, 0)] + Y[(l, 1)] for l in range(1, 5)}
    assert sum(Y.values()) == q * q - q
    assert sum(kc) + k0 == s + q * sp and all(1 <= k <= 4 for k in kc)
    assert sigma + sp + sum(r) == k0
    for i in range(q):
        assert sum(X[i]) == rows[i] - sigma
    for j in range(q):
        assert sum(X[i][j] for i in range(q)) == kc[j] - sp
    for i in range(q):
        for j in range(q):
            b = B[i][j]
            assert sum(b) == q - 1 and sum((l + 1) * b[l] for l in range(4)) == s + q * X[i][j] - rows[i] - kc[j]
    for l in range(4):
        for i in range(q):
            assert sum(B[i][j][l] for j in range(q)) == Yl[l + 1]
        for j in range(q):
            assert sum(B[i][j][l] for i in range(q)) == Yl[l + 1]
        assert sum(X[i][j] * B[i][j][l] for i in range(q) for j in range(q)) == (l + 1) * Yl[l + 1] - Y[(l + 1, 1)]
        assert sum(Cm[t][l] for t in range(q - 1)) == Yl[l + 1]
        assert sum(r[t] * Cm[t][l] for t in range(q - 1)) == Y[(l + 1, 1)]
    for t in range(q - 1):
        assert sum(Cm[t]) == q and sum((l + 1) * Cm[t][l] for l in range(4)) == s + q * r[t] - k0
    nR = sum(r)
    msz = sum(map(sum, X))
    assert msz + nR + sigma + sp == s
    lhs = C2(msz) - sum(C2(k - sigma) for k in rows) - sum(C2(k - sp) for k in kc)
    assert lhs == sum(Y[(l, 0)] * C2(l) + Y[(l, 1)] * C2(l - 1) for l in range(1, 5))
    assert msz * nR == sum(Y[(l, 1)] * (l - 1) for l in range(1, 5))


def types(q, sigma, a):
    out = []
    for k0 in range(1, 5):
        if a[k0 - 1] == 0:
            continue
        for sp in (0, 1):
            if sp == 1 and k0 - sigma < 1:
                continue
            if sp == 0 and q - (k0 - sigma) < 1:
                continue
            out.append((k0, sp))
    return out


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    for k0, sp in types(q, sigma, a):
        t0 = time.time()
        st, sol = model(q, sigma, a, k0, sp, tl)
        print(q, sigma, a, "O'-type k0=%d sigma'=%d" % (k0, sp), st, '%.1fs' % (time.time() - t0),
              ('Y=%s kc=%s' % ({k: v for k, v in sol['Y'].items() if v}, sol['kc'])) if sol else '', flush=True)
