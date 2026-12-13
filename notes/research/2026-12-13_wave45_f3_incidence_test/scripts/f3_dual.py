"""Literal incidence-level F_3 model (W38 §2.5, generalised to any pencil profile; needs 3 does not divide q).

Unknowns: x_P in {0,1} for every point P != O (x_O = sigma), g_L in F_3 for every line L not through O,
k_M in {1..4} for every line M through O (a_k of them equal to k).
  (a') for every P != O, on the pencil line M:  sum_{L ∋ P, L not∋ O} g_L == (s - q - k_M) + q x_P   (mod 3)
       [equivalently G(P) in {c_M, c_M + q}: x_P is read off G(P), as in W38 (a)]
  (b') sum_{P in M - O} x_P == k_M - sigma                                   (exact pencil)
  (c') for every L not through O: N(L) := sum_{P in L} x_P == 1 + g_L (mod 3), and
       mode 'exact': 1 <= N(L) <= 4 ;  'block': N(L) >= 1 ;  'F3': no range condition.
'exact' is equivalent to the original problem; 'F3' keeps every mod-3 incidence condition and drops the
integer range only (memo §2: it is equivalent to "some set has the pencil profile", i.e. always feasible).

usage: python3 f3_dual.py q sigma a1,a2,a3,a4 mode [timelimit]
"""
import sys, time
from ortools.sat.python import cp_model
from plane import Plane


def solve(q, sigma, a, mode, tl=120, P=None):
    assert q % 3 != 0
    P = P or Plane(q)
    s = sum((k + 1) * a[k] for k in range(4)) - q * sigma
    O = P.point((0, 1, 0))
    pencil = P.through[O]
    off = [j for j in range(P.N) if j not in pencil]
    m = cp_model.CpModel()
    x = {i: m.NewBoolVar('x%d' % i) for i in range(P.N) if i != O}
    g = {j: m.NewIntVar(0, 2, 'g%d' % j) for j in off}
    oh = {M: [m.NewBoolVar('k%d_%d' % (M, k)) for k in range(1, 5)] for M in pencil}
    kM = {}
    for M in pencil:
        m.AddExactlyOne(oh[M])
        kM[M] = sum(k * oh[M][k - 1] for k in range(1, 5))
        m.Add(sum(x[i] for i in P.L[M] if i != O) == kM[M] - sigma)
    for k in range(1, 5):
        m.Add(sum(oh[M][k - 1] for M in pencil) == a[k - 1])
    # symmetry: PGL(2,q) on the pencil is 3-transitive -> the three largest loads on three fixed pencil lines
    loads = sorted([k for k in range(1, 5) for _ in range(a[k - 1])], reverse=True)
    for M, k in zip(pencil[:3], loads[:3]):
        m.Add(oh[M][k - 1] == 1)
    big = 3 * (q + 2) + 12
    for i in x:
        M = next(j for j in P.through[i] if j in pencil)
        G = sum(g[L] for L in P.through[i] if L != M)
        t = m.NewIntVar(-big, big, 't%d' % i)
        m.Add(G - (s - q) + kM[M] - q * x[i] == 3 * t)
    for L in off:
        N = sum(x[i] for i in P.L[L])
        t = m.NewIntVar(-big, big, 'u%d' % L)
        m.Add(N - 1 - g[L] == 3 * t)
        if mode in ('exact', 'block'):
            m.Add(N >= 1)
        if mode == 'exact':
            m.Add(N <= 4)
    sv = cp_model.CpSolver()
    sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = tl
    st = sv.Solve(m)
    name = sv.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = {i for i in x if sv.Value(x[i])} | ({O} if sigma else set())
        # independent recheck
        pen = sorted(sum(1 for i in P.L[M] if i in S) for M in pencil)
        assert pen == sorted(loads), pen
        for L in off:
            n = sum(1 for i in P.L[L] if i in S)
            assert (n - 1 - sv.Value(g[L])) % 3 == 0
            if mode == 'exact':
                assert 1 <= n <= 4
            if mode == 'block':
                assert n >= 1
        for i in x:
            M = next(j for j in P.through[i] if j in pencil)
            G = sum(sv.Value(g[L]) for L in P.through[i] if L != M)
            kk = sum(1 for u in P.L[M] if u in S)
            assert (G - (s - q) + kk - q * (i in S)) % 3 == 0
        name += '(rechecked)'
    return name


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    t0 = time.time()
    print(q, sigma, a, sys.argv[4], solve(q, sigma, a, sys.argv[4], float(sys.argv[5]) if len(sys.argv) > 5 else 120),
          '%.1fs' % (time.time() - t0))
