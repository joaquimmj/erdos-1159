#!/usr/bin/env python3
"""Formula engine for PG(2,q): field tables, formula grammar, line loads, greedy repair.

A formula F defines, for every field F_q given by tables (prime p, or q = 9, 27
encoded in base 3), a point set S_F = A_F u I_F of PG(2,q):
  A_F  subset of the affine plane {(x,y)}  (point (x:y:1))
  I_F  subset of the line at infinity, indexed by slope t in F_q (point (1:t:0))
       plus the vertical direction 'inf' (point (0:1:0)).
Formulas only use parameters independent of q (small integers, fractions of q,
the least primitive root), so one formula = one uniform family over all q.

Grammar (genotype = dict):
  clauses: list of clauses (union); clause = list of atoms (intersection)
  atom = (poly, kind, args)
    poly : integer coefficient vector over MONOS (evaluated in F_q)
    kind : 'int'   rep(poly) in [lo, lo+K)         lo in {0, q//2, q//3, q//4} (choice index), K const
           'geo'   poly = g^i for some s <= i < s+K  (discrete-log interval, g least primitive root)
           'sq'    poly in {i^2 : 0 <= i < K}       (squares of small integers)
           'res'   poly != 0 and dlog(poly) = r mod m, m in {2,3,4,6}   (dense filter)
           'frac'  rep(poly) < q*num/den            (dense filter, order)
           'cmp'   rep(poly) < rep(poly2)            (dense filter, order; args=(poly2,))
  inf: (k, with_vertical): I = {t : rep(t) < k} u ({vertical} if with_vertical)
rep(a) = integer representative in [0,q) (base-3 digit value for q = 3^r).
"""
import numpy as np

MONOS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (3, 0), (2, 1), (1, 2), (0, 3)]


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


class Field:
    """Tables for F_q; elements are 0..q-1 with rep(a) = a."""

    def __init__(self, q):
        self.q = q
        if is_prime(q):
            p, r = q, 1
            a = np.arange(q)
            self.ADD = (a[:, None] + a[None, :]) % q
            self.MUL = (a[:, None] * a[None, :]) % q
        else:
            p, r = 3, {9: 2, 27: 3, 81: 4, 243: 5}[q]
            irr = {2: [1, 0, 1], 3: [1, 2, 0, 1], 4: [2, 0, 0, 1, 1], 5: [1, 2, 0, 0, 0, 1]}[r]
            # irr: coefficients c0..cr of monic irreducible poly over F_3
            def digits(n):
                return [(n // 3 ** i) % 3 for i in range(r)]
            def undig(d):
                return sum(int(d[i]) * 3 ** i for i in range(r))
            def pmul(u, v):
                prod = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r):
                        prod[i + j] = (prod[i + j] + u[i] * v[j]) % 3
                for k in range(2 * r - 2, r - 1, -1):
                    c = prod[k]
                    if c:
                        for i in range(r + 1):
                            prod[k - r + i] = (prod[k - r + i] - c * irr[i]) % 3
                return prod[:r]
            D = [digits(n) for n in range(q)]
            self.ADD = np.array([[undig([(D[i][k] + D[j][k]) % 3 for k in range(r)]) for j in range(q)] for i in range(q)])
            self.MUL = np.array([[undig(pmul(D[i], D[j])) for j in range(q)] for i in range(q)])
        self.p, self.r = p, r
        self.NEG = np.array([int(np.where(self.ADD[a] == 0)[0][0]) for a in range(q)])
        # primitive root: least element (by rep) of order q-1
        for g in range(2, q):
            pw, x = [1], 1
            for _ in range(q - 2):
                x = self.MUL[x, g]
                pw.append(x)
            if len(set(pw)) == q - 1:
                break
        self.g = g
        self.POW = np.array(pw)  # POW[i] = g^i
        self.LOG = np.full(q, -1)
        self.LOG[self.POW] = np.arange(q - 1)
        X, Y = np.meshgrid(np.arange(q), np.arange(q), indexing='ij')
        self.X, self.Y = X, Y
        self.mono = {}
        for (i, j) in MONOS:
            v = np.ones((q, q), dtype=np.int64)
            for _ in range(i):
                v = self.MUL[v, X]
            for _ in range(j):
                v = self.MUL[v, Y]
            self.mono[(i, j)] = v
        self.intval = {}

    def const(self, c):
        """image of integer c in F_q (prime subfield)."""
        return c % self.p if self.r == 1 else (c % 3)

    def poly(self, coeffs):
        key = tuple(coeffs)
        out = np.zeros((self.q, self.q), dtype=np.int64)
        for c, m in zip(coeffs, MONOS):
            if c:
                cc = self.const(c)
                out = self.ADD[out, self.MUL[cc, self.mono[m]]]
        return out


def eval_atom(F, atom):
    poly, kind, args = atom
    v = F.poly(poly)
    q = F.q
    if kind == 'int':
        lo_i, K = args
        lo = [0, q // 2, q // 3, q // 4][lo_i]
        return (v >= lo) & (v < lo + K)
    if kind == 'geo':
        s, K = args
        lg = F.LOG[v]
        return (lg >= 0) & (lg >= s) & (lg < s + K)
    if kind == 'sq':
        (K,) = args
        T = np.zeros(q, bool)
        for i in range(K):
            T[F.MUL[F.const(i), F.const(i)]] = True
        return T[v]
    if kind == 'res':
        m, r = args
        lg = F.LOG[v]
        return (lg >= 0) & (lg % m == r % m)
    if kind == 'frac':
        num, den = args
        return v * den < q * num
    if kind == 'cmp':
        (poly2,) = args
        return v < F.poly(poly2)
    raise ValueError(kind)


def eval_formula(F, f):
    q = F.q
    A = np.zeros((q, q), bool)
    for clause in f['clauses']:
        m = np.ones((q, q), bool)
        for atom in clause:
            m &= eval_atom(F, atom)
        A |= m
    k, vert = f['inf']
    I = np.arange(q) < k
    return A, I, bool(vert)


class Geometry:
    """Line loads for S = A u I u {vertical?} in PG(2,q), using tables."""

    def __init__(self, F):
        self.F = F
        q = F.q
        # line y = a x + b  -> for each a: column index ADD[MUL[a,x], b]
        self.big = q > 260
        if not self.big:
            ax = F.MUL[:, :]  # ax[a,x]
            self.IDX = F.ADD[ax[:, None, :], np.arange(q)[None, :, None]]  # IDX[a,b,x]

    def loads(self, A, I, vert):
        F, q = self.F, self.F.q
        xs = np.arange(q)
        if not self.big:
            L = A[xs[None, None, :], self.IDX].sum(-1)
        else:
            L = np.empty((q, q), dtype=np.int64)
            for a in range(q):
                idx = F.ADD[F.MUL[a][None, :], np.arange(q)[:, None]]  # [b,x]
                L[a] = A[xs[None, :], idx].sum(-1)
        L = L + I[:, None].astype(np.int64)  # infinite point (1:a:0) lies on all lines of slope a
        V = A.sum(1) + int(vert)
        Linf = int(I.sum()) + int(vert)
        return L, V, Linf

    def score(self, A, I, vert):
        L, V, Linf = self.loads(A, I, vert)
        cap = max(L.max(), V.max(), Linf)
        miss = int((L == 0).sum() + (V == 0).sum() + (Linf == 0))
        size = int(A.sum() + I.sum() + vert)
        return cap, miss, size, (L, V, Linf)

    def repair(self, A, I, vert, LVL=None):
        """Greedy: for each still-missed line, add the point on it minimizing the
        resulting max load over lines through that point (ties: smaller sum)."""
        F, q = self.F, self.F.q
        A, I = A.copy(), I.copy()
        if LVL is None:
            L, V, Linf = self.loads(A, I, vert)
        else:
            L, V, Linf = LVL
            L, V = L.copy(), V.copy()
        aa = np.arange(q)
        added = 0
        if Linf == 0:
            vert = True; Linf = 1; V += 1; added += 1
        def add_aff(x, y):
            nonlocal Linf
            A[x, y] = True
            b = F.ADD[y, F.NEG[F.MUL[aa, x]]]  # b' = y - a' x for all a'
            L[aa, b] += 1
            V[x] += 1
        def add_inf(a):
            nonlocal Linf
            I[a] = True
            L[a, :] += 1
            Linf += 1
        def cost_aff(x, y):
            b = F.ADD[y[:, None], F.NEG[F.MUL[aa[None, :], x[:, None]]]]  # [cand, a']
            Lc = L[aa[None, :], b]
            mx = np.maximum(Lc.max(1), V[x])
            sm = Lc.sum(1) + V[x]
            return mx, sm
        for a in range(q):
            for bb in np.where(L[a] == 0)[0]:
                if L[a, bb] != 0:
                    continue
                y = F.ADD[F.MUL[a, aa], bb]
                mx, sm = cost_aff(aa, y)
                key = mx * 10 ** 7 + sm
                j = int(np.argmin(key))
                imx = max(L[a].max(), Linf)
                if imx < mx[j]:
                    add_inf(a)
                else:
                    add_aff(int(aa[j]), int(y[j]))
                added += 1
        for x in np.where(V == 0)[0]:
            if V[x] != 0:
                continue
            ys = aa
            mx, sm = cost_aff(np.full(q, x), ys)
            j = int(np.argmin(mx * 10 ** 7 + sm))
            add_aff(int(x), int(ys[j]))
            added += 1
        cap = max(L.max(), V.max(), Linf)
        assert (L > 0).all() and (V > 0).all() and Linf > 0
        return cap, added, A, I, vert


def to_points(F, A, I, vert):
    """homogeneous coordinates (as field elements); for prime q these are integers mod q."""
    pts = [(int(x), int(y), 1) for x, y in zip(*np.where(A))]
    pts += [(1, int(t), 0) for t in np.where(I)[0]]
    if vert:
        pts.append((0, 1, 0))
    return pts


def fmt(f):
    names = ['1', 'x', 'y', 'x^2', 'xy', 'y^2', 'x^3', 'x^2y', 'xy^2', 'y^3']
    def P(c):
        s = '+'.join(f"{v}{'*' + names[i] if i else ''}" if names[i] != '1' else f"{v}" for i, v in enumerate(c) if v)
        return s.replace('+-', '-') or '0'
    out = []
    for cl in f['clauses']:
        parts = []
        for poly, kind, args in cl:
            if kind == 'cmp':
                parts.append(f"rep({P(poly)})<rep({P(args[0])})")
            elif kind == 'int':
                lo = ['0', 'q/2', 'q/3', 'q/4'][args[0]]
                parts.append(f"rep({P(poly)}) in [{lo},{lo}+{args[1]})")
            elif kind == 'geo':
                parts.append(f"log_g({P(poly)}) in [{args[0]},{args[0]+args[1]})")
            elif kind == 'sq':
                parts.append(f"{P(poly)} in {{i^2:i<{args[0]}}}")
            elif kind == 'res':
                parts.append(f"log_g({P(poly)})={args[1]} mod {args[0]}")
            elif kind == 'frac':
                parts.append(f"rep({P(poly)})<{args[0]}q/{args[1]}")
        out.append(' & '.join(parts))
    return ' | '.join('(' + c + ')' for c in out) + f"  ; inf: rep(t)<{f['inf'][0]}{' +vert' if f['inf'][1] else ''}"
