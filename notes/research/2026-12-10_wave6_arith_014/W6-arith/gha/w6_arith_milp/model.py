"""Integrality-aware counting model for cap-4 blocking sets in a projective plane of order q.

Layers:
  P : integer point-profile frequencies x_a (a in S), z_a (a off S); first + second moments.
  L : integer line-profile frequencies y_{i,b} (i=2,3,4); b_j = #lines of type j meeting L in S.
      y_1 is determined by x.  Linking with point second moments (flag pairs).
  T : integer ordered-triangle counts T[(i,j,k),(e12,e13,e23)], linked to line second moments
      and point third moments; S3 symmetry.
All constraints are equalities with integer coefficients over nonneg integer variables.
"""
import itertools, math
from collections import defaultdict

TYPES = (1, 2, 3, 4)


def tvec(q, s, t3):
    N = q * q + q + 1
    D = -(s * s - (4 * q + 5) * s + 4 * N)
    if D < 0 or D % 2:
        return None
    D //= 2
    t2 = D - t3
    if t2 < 0:
        return None
    num = s * (s - 1) - 2 * t2 - 6 * t3
    if num % 12:
        return None
    t4 = num // 12
    t1 = N - D - t4
    if t1 < 0 or t4 < 0:
        return None
    t = {1: t1, 2: t2, 3: t3, 4: t4}
    assert sum(i * t[i] for i in TYPES) == s * (q + 1)
    return t


def point_profiles(q, target):
    """a=(a1..a4) >=0, sum=q+1, a2+2a3+3a4=target"""
    out = []
    for a4 in range(target // 3 + 1):
        for a3 in range((target - 3 * a4) // 2 + 1):
            a2 = target - 3 * a4 - 2 * a3
            a1 = q + 1 - a2 - a3 - a4
            if a1 >= 0:
                out.append((a1, a2, a3, a4))
    return out


def line_profiles(q, s, i, t):
    """b=(b1..b4): sum b = i q ; sum (j-1) b_j = i (s-i); 0<=b_j<=t_j-delta_ij ;
    c = t - e_i - b must satisfy sum c = (q+1-i) q (automatic) and sum j c_j=(q+1-i)(s-i) (automatic)."""
    out = []
    cap = {j: t[j] - (1 if j == i else 0) for j in TYPES}
    tot = i * q
    tgt = i * (s - i)
    for b4 in range(min(cap[4], tgt // 3) + 1):
        for b3 in range(min(cap[3], (tgt - 3 * b4) // 2) + 1):
            b2 = tgt - 3 * b4 - 2 * b3
            if b2 > cap[2]:
                continue
            b1 = tot - b2 - b3 - b4
            if 0 <= b1 <= cap[1]:
                out.append((b1, b2, b3, b4))
    return out


class Model:
    def __init__(self, q, s, t, layers=('P', 'L', 'T'), extra=()):
        self.q, self.s, self.t = q, s, t
        self.N = q * q + q + 1
        self.vars = []          # names
        self.vidx = {}
        self.ub = []
        self.eqs = []           # (dict var->coef, rhs, tag)
        self.layers = layers
        self.build(extra)

    def var(self, name, ub=None):
        if name not in self.vidx:
            self.vidx[name] = len(self.vars)
            self.vars.append(name)
            self.ub.append(ub)
        return name

    def eq(self, row, rhs, tag):
        row = {k: v for k, v in row.items() if v}
        if not row:
            if rhs != 0:
                self.eqs.append(({}, rhs, tag))  # infeasible constant row
            return
        self.eqs.append((row, rhs, tag))

    def build(self, extra):
        q, s, t, N = self.q, self.s, self.t, self.N
        Pin = point_profiles(q, s - 1)
        if 'm' in self.layers:   # w.l.o.g. S minimal: every point of S on a tangent
            Pin = [a for a in Pin if a[0] >= 1]
        if 'B' in self.layers:   # Jamison / Blokhuis-Brouwer (Desarguesian): tangents >= 2q+1-s
            Pin = [a for a in Pin if a[0] >= 2 * q + 1 - s]
        Pout = point_profiles(q, s - q - 1)
        self.Pin, self.Pout = Pin, Pout
        X = {a: self.var(('x', a), s) for a in Pin}
        Z = {a: self.var(('z', a), N - s) for a in Pout}
        self.X, self.Z = X, Z
        self.eq({X[a]: 1 for a in Pin}, s, 'P0in')
        self.eq({Z[a]: 1 for a in Pout}, N - s, 'P0out')
        for i in TYPES:
            self.eq({X[a]: a[i - 1] for a in Pin}, i * t[i], ('P1in', i))
            self.eq({Z[a]: a[i - 1] for a in Pout}, (q + 1 - i) * t[i], ('P1out', i))
        for i in TYPES:
            for j in TYPES:
                if j < i:
                    continue
                row = defaultdict(int)
                for a in Pin:
                    row[X[a]] += a[i - 1] * a[j - 1]
                for a in Pout:
                    row[Z[a]] += a[i - 1] * a[j - 1]
                self.eq(row, t[i] * t[j] + (q * t[i] if i == j else 0), ('P2', i, j))
        if 'L' not in self.layers:
            return
        d = lambda u, v: 1 if u == v else 0
        # line profiles
        Y = {}
        for i in (2, 3, 4):
            Lp = line_profiles(q, s, i, t)
            if 'B' in self.layers:  # Jamison applied to AG(2,q)=PG minus this line
                Lp = [b for b in Lp if b[0] >= 2 * q - 1 - s + i]
            Y[i] = {b: self.var(('y', i, b), t[i]) for b in Lp}
            self.eq({Y[i][b]: 1 for b in Lp}, t[i], ('L0', i))
            for j in TYPES:
                row = defaultdict(int)
                for b in Lp:
                    row[Y[i][b]] += b[j - 1]
                for a in Pin:
                    row[X[a]] -= a[i - 1] * (a[j - 1] - d(i, j))
                self.eq(row, 0, ('L1', i, j))
        self.Y = Y

        def Bvec(i, b, sig):  # B^sig_j for line type i with in-profile b
            if sig == 1:
                return b
            return tuple(t[j] - d(i, j) - b[j - 1] for j in TYPES)

        if 'T' not in self.layers:
            return
        # triangle variables with S3 symmetry: canonical representative
        def canon(types, pat):
            # pat = (e12,e13,e23); vertices indexed by pair of lines
            best = None
            for perm in itertools.permutations(range(3)):
                ty = tuple(types[perm[r]] for r in range(3))
                e = {}
                for (u, v), val in zip(((0, 1), (0, 2), (1, 2)), pat):
                    e[frozenset((u, v))] = val
                pt = tuple(e[frozenset((perm[u], perm[v]))] for (u, v) in ((0, 1), (0, 2), (1, 2)))
                key = (ty, pt)
                if best is None or key < best:
                    best = key
            return best
        self.canon = canon
        Tv = {}
        for types in itertools.product(TYPES, repeat=3):
            for pat in itertools.product((0, 1), repeat=3):
                c = canon(types, pat)
                Tv[(types, pat)] = self.var(('T',) + c)
        self.Tv = Tv
        # P3_sigma(i,j,k)
        def P3(sig, i, j, k):
            row = defaultdict(int)
            P = Pin if sig else Pout
            V = X if sig else Z
            for a in P:
                row[V[a]] += a[i - 1] * (a[j - 1] - d(i, j)) * (a[k - 1] - d(i, k) - d(j, k))
            return row
        for i in TYPES:
            for j in TYPES:
                for k in TYPES:
                    for sg in (0, 1):
                        for tau in (0, 1):
                            if (k, tau) < (j, sg):
                                continue  # symmetric in (j,sg)<->(k,tau)
                            row = defaultdict(int)
                            rhs = 0
                            # LHS sum_L B_j^sg B_k^tau
                            if i == 1:
                                for a in Pin:
                                    b = tuple(a[r] - d(1, r + 1) for r in range(4))
                                    Bj = Bvec(1, b, sg)[j - 1]
                                    Bk = Bvec(1, b, tau)[k - 1]
                                    row[X[a]] += a[0] * Bj * Bk
                                    if j == k and sg == tau:
                                        row[X[a]] -= a[0] * Bj
                            else:
                                for b, v in Y[i].items():
                                    Bj = Bvec(i, b, sg)[j - 1]
                                    Bk = Bvec(i, b, tau)[k - 1]
                                    row[v] += Bj * Bk
                                    if j == k and sg == tau:
                                        row[v] -= Bj
                            if sg == tau:
                                for v, c in P3(sg, i, j, k).items():
                                    row[v] -= c
                            for e in (0, 1):
                                row[Tv[((i, j, k), (sg, tau, e))]] -= 1
                            self.eq(row, rhs, ('L2', i, j, k, sg, tau))
        for e in extra:
            e(self)

    # ---------- evaluation on actual data ----------
    def assignment(self, st):
        val = {}
        for a, v in self.X.items():
            val[v] = st['xin'].get(a, 0)
        for a, v in self.Z.items():
            val[v] = st['zout'].get(a, 0)
        if hasattr(self, 'Y'):
            for i in self.Y:
                for b, v in self.Y[i].items():
                    val[v] = st['y'].get((i, b), 0)
            # check no profile missing
            for (i, b), c in st['y'].items():
                if i >= 2:
                    assert b in self.Y[i], ('missing line profile', i, b)
        for a in st['xin']:
            assert a in self.X, ('missing in-profile', a)
        for a in st['zout']:
            assert a in self.Z, ('missing out-profile', a)
        if hasattr(self, 'Tv'):
            for (types, pat), v in self.Tv.items():
                c = st['T'].get((types, pat), 0)
                if v in val:
                    assert val[v] == c, ('T symmetry broken', types, pat, val[v], c)
                val[v] = c
        return val

    def check(self, val):
        bad = []
        for row, rhs, tag in self.eqs:
            lhs = sum(c * val.get(v, 0) for v, c in row.items())
            if lhs != rhs:
                bad.append((tag, lhs, rhs))
        return bad

    # ---------- solvers ----------
    def solve_highs(self, integer=True, time_limit=600, objective=None):
        import numpy as np
        from scipy.optimize import milp, LinearConstraint, Bounds
        from scipy.sparse import lil_matrix
        n = len(self.vars)
        m = len(self.eqs)
        A = lil_matrix((m, n))
        b = np.zeros(m)
        for r, (row, rhs, tag) in enumerate(self.eqs):
            for v, c in row.items():
                A[r, self.vidx[v]] = c
            b[r] = rhs
        ub = np.array([np.inf if u is None else u for u in self.ub], dtype=float)
        c = np.zeros(n)
        if objective:
            for v, w in objective.items():
                c[self.vidx[v]] = w
        res = milp(c, constraints=LinearConstraint(A.tocsr(), b, b), bounds=Bounds(0, ub),
                   integrality=np.ones(n) if integer else np.zeros(n),
                   options=dict(time_limit=time_limit, disp=False))
        return res

    def solve_cpsat(self, time_limit=600, workers=1):
        from ortools.sat.python import cp_model
        M = cp_model.CpModel()
        big = 10 ** 7
        V = {v: M.NewIntVar(0, self.ub[self.vidx[v]] if self.ub[self.vidx[v]] is not None else big, str(self.vidx[v]))
             for v in self.vars}
        for row, rhs, tag in self.eqs:
            M.Add(sum(c * V[v] for v, c in row.items()) == rhs)
        sol = cp_model.CpSolver()
        sol.parameters.max_time_in_seconds = time_limit
        sol.parameters.num_workers = workers
        st = sol.Solve(M)
        return sol.StatusName(st), sol, V
