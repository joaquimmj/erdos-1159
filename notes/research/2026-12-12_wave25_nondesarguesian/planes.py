#!/usr/bin/env python3
"""Finite projective planes of small order, built from scratch, with axiom checks.

Planes (name -> construction):
  PG<q>          Desarguesian plane, from the regular spread of GF(q)^2 (q a prime power)
  HALL<q>        Hall plane of order q = r^2: Desarguesian spread with the regulus
                 {y = m x : m in GF(r)} u {x = 0} replaced by its opposite regulus
  DHALL<q>       dual of HALL<q> (points and lines swapped)
  HUGHES9        Hughes plane of order 9 (regular nearfield of order 9, Singer matrix of order 13)
  GTF<q>         semifield plane of the generalized twisted field x o y = x y - c x^a y^b
                 (q = 27, 81, 243: a = 3, b = 9; q = 64: a = 4, b = 16), c chosen automatically
  KNUTH<q>       semifield plane of Knuth's binary semifield x o y = x y + (x Tr y + y Tr x)^2,
                 q = 2^n, n odd (q = 32)
  SF16, SFB16    semifield planes of order 16 from presemifields 2-dimensional over GF(4) (see sf16);
                 non-Desarguesian by plane_check; we did not test whether SF16 and SFB16 are isomorphic

Every plane is returned as a list of lines; a line is a sorted tuple of point indices 0..N-1,
N = q^2 + q + 1.  For translation planes, points 0..q^2-1 are the affine vectors, point q^2 + i is the
ideal point of spread component i, and the LAST line is the line at infinity.

usage: python3 planes.py NAME [--check] [--write FILE]
"""
import itertools, random, sys
import numpy as np

# ---------------------------------------------------------------- finite fields

def _polymulmod(a, b, mod, p):
    # polynomials as coefficient lists, low degree first
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    n = len(mod) - 1
    for d in range(len(res) - 1, n - 1, -1):
        c = res[d]
        if c:
            for k in range(n + 1):
                res[d - n + k] = (res[d - n + k] - c * mod[k]) % p
    return (res + [0] * n)[:n]


def _irreducible(p, h):
    # smallest monic irreducible polynomial of degree h over GF(p) whose root is primitive
    for coeffs in itertools.product(range(p), repeat=h):
        mod = list(coeffs) + [1]
        if mod[0] == 0:
            continue
        # order of x modulo mod must be p^h - 1
        q = p ** h
        x = [0, 1] + [0] * (h - 2) if h > 1 else None
        if h == 1:
            return mod
        cur = [1] + [0] * (h - 1)
        order = None
        for e in range(1, q):
            cur = _polymulmod(cur, x, mod, p)
            if cur == [1] + [0] * (h - 1):
                order = e
                break
        if order == q - 1:
            return mod
    raise ValueError


class GF:
    """GF(p^h); elements are ints 0..q-1 (base-p digits = polynomial coefficients)."""

    def __init__(self, p, h):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        digits = [[(a // p ** k) % p for k in range(h)] for a in range(q)]
        enc = lambda d: sum(c * p ** k for k, c in enumerate(d))
        self.add = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                self.add[a, b] = enc([(x + y) % p for x, y in zip(digits[a], digits[b])])
        self.neg = np.array([enc([(-x) % p for x in digits[a]]) for a in range(q)])
        mod = _irreducible(p, h)
        # log tables from primitive element x (= p if h > 1, else a primitive root)
        if h == 1:
            g = next(g for g in range(2, p) if len({pow(g, e, p) for e in range(p - 1)}) == p - 1) if p > 2 else 1
            powers = [pow(g, e, p) for e in range(q - 1)]
        else:
            powers = []
            cur = [1] + [0] * (h - 1)
            for e in range(q - 1):
                powers.append(enc(cur))
                cur = _polymulmod(cur, [0, 1], mod, p)
        assert len(set(powers)) == q - 1
        self.exp = powers
        self.log = {v: e for e, v in enumerate(powers)}
        self.mul = np.zeros((q, q), dtype=np.int64)
        for a in range(1, q):
            for b in range(1, q):
                self.mul[a, b] = powers[(self.log[a] + self.log[b]) % (q - 1)]

    def pw(self, a, e):
        if a == 0:
            return 0 if e else 1
        return self.exp[(self.log[a] * e) % (self.q - 1)]

    def inv(self, a):
        return self.exp[(-self.log[a]) % (self.q - 1)]

    def sub(self, a, b):
        return int(self.add[a, self.neg[b]])

    def subfield(self, r):
        return [a for a in range(self.q) if self.pw(a, r) == a]


# ---------------------------------------------------------------- planes from spreads

def plane_from_spread(F, comps):
    """F: field GF(Q); comps: list of Q+1 sets of vectors of GF(Q)^2 (encoded x*Q+y), each an
    additive subgroup of size Q, pairwise meeting only in 0.  Returns the projective completion."""
    Q = F.q
    V = Q * Q
    add = F.add
    def vadd(v, w):
        return int(add[v // Q, w // Q]) * Q + int(add[v % Q, w % Q])
    lines = []
    for i, U in enumerate(comps):
        U = list(U)
        assert len(U) == Q
        seen = np.zeros(V, dtype=bool)
        for v in range(V):
            if not seen[v]:
                coset = [vadd(v, u) for u in U]
                for w in coset:
                    seen[w] = True
                lines.append(tuple(sorted(coset + [V + i])))
    lines.append(tuple(range(V, V + Q + 1)))
    return lines


def desarguesian_spread(F):
    Q = F.q
    comps = [[x * Q + int(F.mul[x, m]) for x in range(Q)] for m in range(Q)]
    comps.append([0 * Q + y for y in range(Q)])
    return comps


def hall_spread(F):
    Q = F.q
    r = int(round(Q ** 0.5))
    assert r * r == Q
    sub = F.subfield(r)
    assert len(sub) == r
    comps = [[x * Q + int(F.mul[x, m]) for x in range(Q)] for m in range(Q) if m not in sub]
    # opposite regulus: W_alpha = {(a alpha, b alpha) : a, b in GF(r)}, alpha in GF(Q)^*/GF(r)^*
    reps, covered = [], set()
    for al in range(1, Q):
        if al in covered:
            continue
        reps.append(al)
        for a in sub:
            if a:
                covered.add(int(F.mul[a, al]))
    assert len(reps) == r + 1
    for al in reps:
        comps.append([int(F.mul[a, al]) * Q + int(F.mul[b, al]) for a in sub for b in sub])
    assert len(comps) == Q + 1
    return comps


def semifield_spread(F, op):
    """op(x, m) = x o m, a presemifield multiplication (additive in x, no zero divisors)."""
    Q = F.q
    comps = [[x * Q + op(x, m) for x in range(Q)] for m in range(Q)]
    comps.append([y for y in range(Q)])
    return comps


def presemifield_ok(F, op):
    for x in range(1, F.q):
        for m in range(1, F.q):
            if op(x, m) == 0:
                return False
    return True


def gtf(F, a, b):
    """x o y = x y - c x^a y^b, first c (by index) without zero divisors."""
    for c in range(1, F.q):
        op = lambda x, y, c=c: F.sub(int(F.mul[x, y]), int(F.mul[c, F.mul[F.pw(x, a), F.pw(y, b)]]))
        if presemifield_ok(F, op):
            return c, op
    raise ValueError("no c")


def knuth_binary(F):
    assert F.p == 2 and F.h % 2 == 1
    tr = [0] * F.q
    for x in range(F.q):
        t, y = 0, x
        for _ in range(F.h):
            t = int(F.add[t, y]); y = F.pw(y, 2)
        assert t in (0, 1)
        tr[x] = t
    def op(x, y):
        inner = int(F.add[x if tr[y] else 0, y if tr[x] else 0])
        return int(F.add[F.mul[x, y], F.pw(inner, 2)])
    assert presemifield_ok(F, op)
    return op


def sf16(F, variant=0):
    """Presemifield of order 16, 2-dimensional over K = GF(4), sigma = Frobenius of GF(4):
       (x1, x2) o (y1, y2) = (x1 y1 + f x2^sigma y2,  x2 y1 + x1^sigma y2 + g x2^sigma y2^sigma)
    variant 0: f = the GF(4) element encoded 2 (a primitive element), g = 0;
    variant 1: f = 1, g = 1.  GF(16) elements v are read as pairs (v // 4, v % 4) over GF(4);
    both encodings are F_2-vector spaces with XOR addition, so the spread is additive."""
    assert F.q == 16
    K = GF(2, 2)
    f, g = [(2, 0), (1, 1)][variant]
    s = lambda x: K.pw(x, 2)
    def op(x, y):
        x1, x2, y1, y2 = x // 4, x % 4, y // 4, y % 4
        z1 = int(K.add[K.mul[x1, y1], K.mul[f, K.mul[s(x2), y2]]])
        z2 = int(K.add[K.add[K.mul[x2, y1], K.mul[s(x1), y2]], K.mul[g, K.mul[s(x2), s(y2)]]])
        return z1 * 4 + z2
    assert presemifield_ok(F, op)
    return op


# ---------------------------------------------------------------- Hughes plane of order 9

def hughes9():
    F = GF(3, 2)
    sq = {F.pw(a, 2) for a in range(1, 9)}
    # regular nearfield of order 9: a o b = a b if b is a square, a^3 b otherwise
    def nmul(a, b):
        if a == 0 or b == 0:
            return 0
        return int(F.mul[a, b]) if b in sq else int(F.mul[F.pw(a, 3), b])
    # check associativity and right distributivity (a+b) o c = a o c + b o c
    for a, b, c in itertools.product(range(9), repeat=3):
        assert nmul(nmul(a, b), c) == nmul(a, nmul(b, c))
        assert nmul(int(F.add[a, b]), c) == int(F.add[nmul(a, c), nmul(b, c)])
    kern = F.subfield(3)  # GF(3) inside N
    # points: nonzero triples modulo right multiplication by N^*
    def canon(v):
        return min(tuple(nmul(x, k) for x in v) for k in range(1, 9))
    pts = sorted({canon(v) for v in itertools.product(range(9), repeat=3) if any(v)})
    assert len(pts) == 91
    idx = {v: i for i, v in enumerate(pts)}
    # Singer matrix of order 13 over GF(3): companion matrix of x^3 - x - 1 (primitive over GF(3))
    A = [[0, 1, 0], [0, 0, 1], [1, 1, 0]]
    def smul(c, x):  # c in {0,1,2} as GF(3) integer, x in N
        return [0, x, int(F.neg[x])][c]
    def act(v):
        out = []
        for j in range(3):
            s = 0
            for i in range(3):
                s = int(F.add[s, smul(A[i][j], v[i])])
            out.append(s)
        return tuple(out)
    ts = [1] + [t for t in range(9) if t not in kern]
    base = []
    for t in ts:
        L = {canon(v) for v in itertools.product(range(9), repeat=3) if any(v)
             and int(F.add[F.add[v[0], nmul(t, v[1])], v[2]]) == 0}
        base.append(L)
    lines = set()
    for L in base:
        cur = set(L)
        for _ in range(13):
            lines.add(tuple(sorted(idx[v] for v in cur)))
            cur = {canon(act(v)) for v in cur}
    return sorted(lines)


# ---------------------------------------------------------------- registry

def dual(lines):
    N = len(lines)
    pl = [[] for _ in range(N)]
    for j, L in enumerate(lines):
        for P in L:
            pl[P].append(j)
    return [tuple(sorted(x)) for x in pl]


def _field(q):
    for p in (2, 3, 5, 7, 11, 13):
        h = 1
        while p ** h < q:
            h += 1
        if p ** h == q:
            return GF(p, h)
    raise ValueError


def spread_of(name):
    """(F, spread components) for the translation planes; None for HUGHES9 and the duals."""
    import re
    m = re.fullmatch(r"([A-Z]+)(\d*)", name)
    kind, q = m.group(1), int(m.group(2)) if m.group(2) else None
    if kind in ("DHALL", "HUGHES"):
        return None
    F = _field(q)
    if kind == "PG":
        return F, desarguesian_spread(F)
    if kind == "HALL":
        return F, hall_spread(F)
    if kind == "GTF":
        a, b = {27: (3, 9), 64: (4, 16), 81: (3, 9), 243: (3, 9)}[q]
        return F, semifield_spread(F, gtf(F, a, b)[1])
    if kind == "KNUTH":
        return F, semifield_spread(F, knuth_binary(F))
    if kind == "SF" and q == 16:
        return F, semifield_spread(F, sf16(F, 0))
    if kind == "SFB" and q == 16:
        return F, semifield_spread(F, sf16(F, 1))
    raise ValueError(name)


def build(name):
    if name.startswith("DHALL"):
        return dual(build("HALL" + name[5:]))
    if name == "HUGHES9":
        return hughes9()
    F, comps = spread_of(name)
    return plane_from_spread(F, comps)


# ---------------------------------------------------------------- checks

def axioms(lines):
    """Exact check: N = n^2+n+1 lines of size n+1 on N points, any two points on exactly one line,
    any two lines meet in exactly one point."""
    N = len(lines)
    k = len(lines[0])
    n = k - 1
    assert N == n * n + n + 1, "wrong number of lines"
    assert all(len(L) == k and len(set(L)) == k for L in lines), "wrong line size"
    Lm = np.array(lines, dtype=np.int64)
    assert Lm.min() == 0 and Lm.max() == N - 1
    def pairs_once(M):
        a = M[:, :, None] * N + M[:, None, :]
        mask = ~np.eye(M.shape[1], dtype=bool)
        cnt = np.bincount(a[:, mask].ravel(), minlength=N * N).reshape(N, N)
        np.fill_diagonal(cnt, 1)
        return bool((cnt == 1).all())
    ok1 = pairs_once(Lm)
    Pm = np.array(dual(lines), dtype=np.int64)
    ok2 = all(len(x) == k for x in Pm) and pairs_once(Pm)
    return n, ok1 and ok2


class Geo:
    def __init__(self, lines):
        self.lines = [tuple(L) for L in lines]
        N = self.N = len(lines)
        self.pl = dual(lines)
        self.join = np.full((N, N), -1, dtype=np.int32)
        for j, L in enumerate(lines):
            for a in L:
                for b in L:
                    if a != b:
                        self.join[a, b] = j
        self.meet = np.full((N, N), -1, dtype=np.int32)
        for P, ls in enumerate(self.pl):
            for a in ls:
                for b in ls:
                    if a != b:
                        self.meet[a, b] = P
        self.on = [set(L) for L in lines]


def desargues_failures(G, trials, rng):
    """Random Desargues configurations (centre O, triangles a_i, b_i with b_i on O a_i);
    returns (#tested, #failures: side intersections not collinear)."""
    tested = fail = 0
    N = G.N
    while tested < trials:
        O = rng.randrange(N)
        ls = rng.sample(G.pl[O], 3)
        a = [rng.choice([x for x in G.lines[l] if x != O]) for l in ls]
        b = [rng.choice([x for x in G.lines[l] if x != O and x != ai]) for l, ai in zip(ls, a)]
        if G.join[a[0], a[1]] == G.join[a[0], a[2]] or G.join[b[0], b[1]] == G.join[b[0], b[2]]:
            continue
        X = [G.meet[G.join[a[i], a[j]], G.join[b[i], b[j]]] for i, j in ((0, 1), (0, 2), (1, 2))]
        tested += 1
        if len(set(X)) < 3:
            continue  # degenerate: count as holding
        if X[2] not in G.on[G.join[X[0], X[1]]]:
            fail += 1
    return tested, fail


def elation_failures(G, l, trials, rng):
    """(O, l)-Desargues with O on l, sampled over O in l: two side-intersections on l force the third?
    Zero failures over all O in l (exhaustive enough sampling) <=> l is a translation line."""
    fail = 0
    Lset = G.on[l]
    for _ in range(trials):
        O = rng.choice(G.lines[l])
        ls = rng.sample([x for x in G.pl[O] if x != l], 3)
        a = [rng.choice([x for x in G.lines[m] if x != O]) for m in ls]
        if G.join[a[0], a[1]] == G.join[a[0], a[2]]:
            continue
        b1 = rng.choice([x for x in G.lines[ls[0]] if x != O and x != a[0]])
        X = G.meet[G.join[a[0], a[1]], l]
        Y = G.meet[G.join[a[0], a[2]], l]
        b2 = G.meet[G.join[b1, X], ls[1]]
        b3 = G.meet[G.join[b1, Y], ls[2]]
        Z = G.meet[G.join[a[1], a[2]], G.join[b2, b3]]
        if Z not in Lset:
            fail += 1
    return fail


def plane_check(name, lines, des_trials=3000, el_trials=60, el_lines=None, seed=1):
    rng = random.Random(seed)
    n, ok = axioms(lines)
    G = Geo(lines)
    t, f = desargues_failures(G, des_trials, rng)
    Gd = Geo(dual(lines))
    cand = range(G.N) if el_lines is None else el_lines
    tl = sum(1 for l in cand if elation_failures(G, l, el_trials, rng) == 0)
    tp = sum(1 for l in cand if elation_failures(Gd, l, el_trials, rng) == 0)
    return dict(name=name, order=n, axioms=ok, desargues_tested=t, desargues_fail=f,
                translation_lines=tl, translation_points=tp,
                lines_tested_for_translation=len(cand))


if __name__ == "__main__":
    name = sys.argv[1]
    lines = build(name)
    if "--write" in sys.argv:
        out = sys.argv[sys.argv.index("--write") + 1]
        with open(out, "w") as f:
            f.write("%d %d\n" % (len(lines), len(lines[0])))
            for L in lines:
                f.write(" ".join(map(str, L)) + "\n")
    if "--check" in sys.argv:
        N = len(lines)
        el = None if N <= 400 else list(range(0, N, max(1, N // 40))) + [N - 1]
        print(plane_check(name, lines, el_lines=el))


# ---------------------------------------------------------------- light checks for large translation planes

def spread_check(F, comps):
    """Exact: Q+1 additive subgroups of GF(Q)^2 of size Q partitioning the nonzero vectors.  By the
    André / Bruck–Bose construction this is equivalent to plane_from_spread giving a projective plane."""
    Q = F.q
    if len(comps) != Q + 1:
        return False
    owner = np.full(Q * Q, -1, dtype=np.int64)
    for i, U in enumerate(comps):
        U = list(U)
        if len(set(U)) != Q or 0 not in U:
            return False
        Us = set(U)
        for a, b in itertools.product(U, U):  # closed under addition (all pairs)
            if int(F.add[a // Q, b // Q]) * Q + int(F.add[a % Q, b % Q]) not in Us:
                return False
        for u in U:
            if u and owner[u] >= 0:
                return False
            owner[u] = i
    return bool((owner[1:] >= 0).all())


def light_desargues(F, comps, trials, seed=1):
    """Desargues test with all points affine, using coordinates (no N x N tables).
    Returns (#configurations tested, #failures)."""
    rng = random.Random(seed)
    Q = F.q
    comp_of = np.full(Q * Q, -1, dtype=np.int64)
    for i, U in enumerate(comps):
        for u in U:
            if u:
                comp_of[u] = i
    def vsub(v, w):
        return int(F.add[v // Q, F.neg[w // Q]]) * Q + int(F.add[v % Q, F.neg[w % Q]])
    def vadd(v, w):
        return int(F.add[v // Q, w // Q]) * Q + int(F.add[v % Q, w % Q])
    def line(a, b):  # (base point, component)
        return (a, int(comp_of[vsub(b, a)]))
    def on(P, L):
        d = vsub(P, L[0])
        return d == 0 or comp_of[d] == L[1]
    def meet(L, M):
        if L[1] == M[1]:
            return None
        for u in comps[L[1]]:
            P = vadd(L[0], u)
            if on(P, M):
                return P
        raise AssertionError
    tested = fail = 0
    while tested < trials:
        O = rng.randrange(Q * Q)
        a = [rng.randrange(Q * Q) for _ in range(3)]
        if len({O, *a}) < 4:
            continue
        ls = [line(O, x) for x in a]
        if len({l[1] for l in ls}) < 3:
            continue
        b = []
        for L, x in zip(ls, a):
            u = rng.choice([u for u in comps[L[1]] if u])
            y = vadd(O, u)
            if y == x:
                break
            b.append(y)
        if len(b) < 3:
            continue
        sides = []
        ok = True
        for i, j in ((0, 1), (0, 2), (1, 2)):
            X = meet(line(a[i], a[j]), line(b[i], b[j]))
            if X is None:
                ok = False
                break
            sides.append(X)
        if not ok or len(set(sides)) < 3:
            continue
        tested += 1
        if not on(sides[2], line(sides[0], sides[1])):
            fail += 1
    return tested, fail
