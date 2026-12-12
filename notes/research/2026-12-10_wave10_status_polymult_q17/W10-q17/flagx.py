"""Flag-level (line-local) integer counting model for cap-4 blocking sets S in a projective
plane of order q (every line meets S in 1..4 points), |S| = s, line-type vector t.

Variables (all nonneg integers):
  x[a]      : # points of S with profile a=(a1..a4)  (a_j = # j-lines through the point)
  z[b]      : # points off S with profile b
  w[i,M]    : # lines of type i whose i points of S have profile multiset M
  u[i,M,b]  : # flags (X,L), X off S with profile b, L a line of type (i,M) through X
Constraints: every exact double count listed in build(); see README in memo.
"""
import itertools, math, sys
from collections import defaultdict, Counter

TYPES = (1, 2, 3, 4)
d = lambda u, v: 1 if u == v else 0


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
    return {1: t1, 2: t2, 3: t3, 4: t4}


def profiles(q, target, t, minimal_in=False):
    out = []
    for a4 in range(target // 3 + 1):
        for a3 in range((target - 3 * a4) // 2 + 1):
            a2 = target - 3 * a4 - 2 * a3
            a1 = q + 1 - a2 - a3 - a4
            if a1 < 0:
                continue
            a = (a1, a2, a3, a4)
            if any(a[j - 1] > t[j] for j in TYPES):
                continue
            if minimal_in and a1 < 1:
                continue
            out.append(a)
    return out


class Flag:
    def __init__(self, q, s, t, minimal=True, star=True, offstar=True, extra_rows=None, poly=False, mfilter=None, kmax=None):
        self.q, self.s, self.t = q, s, t
        N = self.N = q * q + q + 1
        self.vars, self.vidx, self.ub, self.eqs = [], {}, [], []
        Pin = profiles(q, s - 1, t, minimal)
        if kmax is not None:
            Pin = [a for a in Pin if a[3] <= kmax]
        if poly:  # Lemma P of results/counting/polynomial/NOTE.md (PG(2,p), p prime, S minimal)
            e = s - q - 1
            def okP(a):
                v1, v2, v3, v4 = a
                if v1 < 2 * q + 1 - s: return False
                if e % q: 
                    if v3 + v4 > e: return False
                elif not (v3 + v4 <= e - 1 or v2 == 0): return False
                if (e * (e - 1)) % q:
                    if v4 > e - 1: return False
                elif not (v4 <= e - 2 or v3 == 0): return False
                return True
            Pin = [a for a in Pin if okP(a)]
        Pout = profiles(q, s - q - 1, t)
        self.Pin, self.Pout = Pin, Pout
        X = {a: self.var(('x', a), s) for a in Pin}
        Z = {b: self.var(('z', b), N - s) for b in Pout}
        self.X, self.Z = X, Z
        self.eq({X[a]: 1 for a in Pin}, s, 'x0')
        self.eq({Z[b]: 1 for b in Pout}, N - s, 'z0')
        # line multisets
        Ms = {}
        for i in TYPES:
            cand = [a for a in Pin if a[i - 1] >= 1]
            L = []
            for M in itertools.combinations_with_replacement(range(len(cand)), i):
                prof = [cand[k] for k in M]
                B = [sum(a[j - 1] - d(i, j) for a in prof) for j in TYPES]
                c = [t[j] - d(i, j) - B[j - 1] for j in TYPES]
                if min(c) < 0:
                    continue
                if poly:  # Lemma Delta (same NOTE): w=i secant, e=s-w-p in [0,p-2], s<3p+3-2w
                    ee = s - i - q
                    if 0 <= ee <= q - 2 and s < 3 * q + 3 - 2 * i:
                        beta = t[3] + 2 * t[4] + (i - 1) * (i - 2) - i * (s - q - 2) - ee * (ee - 1)
                        if sum(a[0] for a in prof) < beta:
                            continue
                if mfilter is not None and not mfilter(i, tuple(prof), tuple(c), Pout):
                    continue
                L.append((tuple(prof), tuple(c)))
            Ms[i] = L
        self.Ms = Ms
        W, U = {}, {}
        for i in TYPES:
            offs = [b for b in Pout if b[i - 1] >= 1]
            for (M, c) in Ms[i]:
                W[i, M] = self.var(('w', i, M), t[i])
                for b in offs:
                    # quick prune: b_j - d_ij <= c_j
                    if all(b[j - 1] - d(i, j) <= c[j - 1] for j in TYPES):
                        U[i, M, b] = self.var(('u', i, M, b), (q + 1 - i) * t[i])
        self.W, self.U = W, U
        # F2
        for i in TYPES:
            self.eq({W[i, M]: 1 for (M, c) in Ms[i]}, t[i], ('F2', i))
        # F1
        for i in TYPES:
            for a in Pin:
                row = defaultdict(int)
                for (M, c) in Ms[i]:
                    m = M.count(a)
                    if m:
                        row[W[i, M]] += m
                row[X[a]] -= a[i - 1]
                self.eq(row, 0, ('F1', i, a))
        # U1,U2
        Uby = defaultdict(list)
        for (i, M, b), v in U.items():
            Uby[i, M].append((b, v))
        for i in TYPES:
            for (M, c) in Ms[i]:
                lst = Uby[i, M]
                row = {v: 1 for b, v in lst}
                row[W[i, M]] = row.get(W[i, M], 0) - (q + 1 - i)
                self.eq(row, 0, ('U1', i, M))
                for j in (2, 3, 4):
                    row = defaultdict(int)
                    for b, v in lst:
                        row[v] += b[j - 1] - d(i, j)
                    row[W[i, M]] -= c[j - 1]
                    self.eq(row, 0, ('U2', i, M, j))
        # U3
        Uib = defaultdict(list)
        for (ii, M, bb), v in U.items():
            Uib[ii, bb].append((M, v))
        self.Uib = Uib
        for i in TYPES:
            for b in Pout:
                row = defaultdict(int)
                for M, v in Uib[i, b]:
                    row[v] += 1
                row[Z[b]] -= b[i - 1]
                self.eq(row, 0, ('U3', i, b))
        # second moments (implied, kept as check)
        for i in TYPES:
            for j in TYPES:
                if j < i:
                    continue
                row = defaultdict(int)
                for a in Pin:
                    row[X[a]] += a[i - 1] * a[j - 1]
                for b in Pout:
                    row[Z[b]] += b[i - 1] * b[j - 1]
                self.eq(row, t[i] * t[j] + (q * t[i] if i == j else 0), ('P2', i, j))
        if star:
            # S-star: for Y with profile a: sum_{Y' != Y} a_j(Y') = j t_j - a_j
            for a in Pin:
                for j in (2, 3, 4):
                    row = defaultdict(int)
                    for i in (2, 3, 4):
                        for (M, c) in Ms[i]:
                            m = M.count(a)
                            if not m:
                                continue
                            tot = sum(y[j - 1] for y in M) - a[j - 1]
                            row[W[i, M]] += m * tot
                    row[X[a]] -= j * t[j] - a[j - 1]
                    self.eq(row, 0, ('SS', a, j))
        if offstar:
            for b in Pout:
                for j in (2, 3, 4):
                    row = defaultdict(int)
                    for i in TYPES:
                        for M, v in Uib[i, b]:
                            row[v] += sum(y[j - 1] for y in M)
                    row[Z[b]] -= j * t[j]
                    self.eq(row, 0, ('OS', b, j))
        if extra_rows:
            extra_rows(self)

    def var(self, name, ub=None):
        if name not in self.vidx:
            self.vidx[name] = len(self.vars)
            self.vars.append(name)
            self.ub.append(ub)
        return name

    def eq(self, row, rhs, tag):
        row = {k: v for k, v in row.items() if v}
        self.eqs.append((row, rhs, tag))

    def size(self):
        return len(self.vars), len(self.eqs)

    def solve(self, integer=True, time_limit=300, objective=None):
        import numpy as np
        from scipy.optimize import milp, LinearConstraint, Bounds
        from scipy.sparse import coo_matrix
        n, m = len(self.vars), len(self.eqs)
        r, cidx, val = [], [], []
        bvec = np.zeros(m)
        for k, (row, rhs, tag) in enumerate(self.eqs):
            if not row and rhs != 0:
                return 'INFEAS_TRIVIAL', None
            for v, c in row.items():
                r.append(k); cidx.append(self.vidx[v]); val.append(c)
            bvec[k] = rhs
        A = coo_matrix((val, (r, cidx)), shape=(m, n)).tocsr()
        ub = np.array([np.inf if u is None else u for u in self.ub], dtype=float)
        cc = np.zeros(n)
        if objective:
            for v, w in objective.items():
                cc[self.vidx[v]] = w
        res = milp(cc, constraints=LinearConstraint(A, bvec, bvec), bounds=Bounds(0, ub),
                   integrality=np.ones(n) if integer else np.zeros(n),
                   options=dict(time_limit=time_limit, disp=False))
        st = {0: 'FEAS', 2: 'INFEAS', 1: 'TIMEOUT'}.get(res.status, str(res.status))
        sol = None
        if res.x is not None:
            sol = {self.vars[k]: (round(res.x[k]) if integer else res.x[k]) for k in range(n) if abs(res.x[k]) > 1e-9}
        return st, sol

    def check(self, sol):
        bad = []
        for row, rhs, tag in self.eqs:
            if sum(c * sol.get(v, 0) for v, c in row.items()) != rhs:
                bad.append(tag)
        return bad


if __name__ == '__main__':
    q = int(sys.argv[1]); s = int(sys.argv[2]); t3 = int(sys.argv[3])
    integer = (sys.argv[4] == 'int') if len(sys.argv) > 4 else True
    t = tvec(q, s, t3)
    print('t', t)
    F = Flag(q, s, t)
    print('Pin', len(F.Pin), 'Pout', len(F.Pout), 'Ms', {i: len(F.Ms[i]) for i in TYPES}, 'size', F.size(), flush=True)
    st, sol = F.solve(integer)
    print(st)
    if sol and integer:
        print('check', F.check(sol)[:5])
        for k, v in sorted(sol.items(), key=str):
            if k[0] in 'xzw':
                print(k, v)
