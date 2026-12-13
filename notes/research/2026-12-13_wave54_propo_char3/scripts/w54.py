"""Wave 54 toolkit: generalised Prop O (bijective or repaired centres) for smooth cubics in PG(2,q).

Coordinates follow gfq.PlaneQ: a point is a normalised triple (w, x, y); affine points are (1, x, y).
Lines use the same indexing (dual coordinates); P.lines_through(v) returns the indices of the vectors
orthogonal to v, so for a line l it returns the points on l.
"""
import random

import numpy as np

from gfq import GF, PlaneQ


# ---------------------------------------------------------------- field / plane helpers
def all_coords(P):
    q = P.q
    N = P.N
    C = np.zeros((N, 3), dtype=np.int64)
    idx = np.arange(q * q)
    C[:q * q, 0] = 1
    C[:q * q, 1] = idx // q
    C[:q * q, 2] = idx % q
    C[q * q:q * q + q, 1] = 1
    C[q * q:q * q + q, 2] = np.arange(q)
    C[q * q + q, 2] = 1
    return C


def cross_index(P, A, B):
    """index of the normalised cross product of rows of A and B (arrays (n,3)); used as join / meet."""
    F = P.F
    m, s = F.mul, F.sub
    c0 = s[m[A[:, 1], B[:, 2]], m[A[:, 2], B[:, 1]]]
    c1 = s[m[A[:, 2], B[:, 0]], m[A[:, 0], B[:, 2]]]
    c2 = s[m[A[:, 0], B[:, 1]], m[A[:, 1], B[:, 0]]]
    V = np.stack([c0, c1, c2], axis=1)
    return P.index(P.normv(V))


def frob_pow(F, x, e):
    """x^(p^e)"""
    for _ in range(e):
        x = F.pw(x, F.p)
    return x


# ---------------------------------------------------------------- curves
def weierstrass_points(P, COORD, a2, a4, a6):
    """points of w y^2 = x^3 + a2 x^2 w + a4 x w^2 + a6 w^3"""
    F = P.F
    m, a = F.mul, F.add
    w, x, y = COORD[:, 0], COORD[:, 1], COORD[:, 2]
    lhs = m[w, m[y, y]]
    x2 = m[x, x]
    w2 = m[w, w]
    rhs = a[a[m[x2, x], m[a2, m[x2, w]]], a[m[a4, m[x, w2]], m[a6, m[w2, w]]]]
    return np.where(lhs == rhs)[0]


def weierstrass_smooth(F, a2, a4, a6):
    """odd characteristic: smooth iff h(x) = x^3 + a2 x^2 + a4 x + a6 is squarefree (char 3 formula)."""
    assert F.p == 3
    m, a = F.mul, F.add

    def h(x):
        return int(a[a[m[m[x, x], x], m[a2, m[x, x]]], a[m[a4, x], a6]])
    if a2 == 0:
        return a4 != 0
    # h' = 2 a2 x + a4 ; root r = -a4 / (2 a2)
    two_a2 = int(a[a2, a2])
    r = int(F.neg[m[a4, F.inv[two_a2]]])
    return h(r) != 0


# ---------------------------------------------------------------- YES families
def SA_family(F, e):
    """S_A-type two-graph {(x, x^(p^e))} u {(x, nu x^(p^e))} u {(0:1:0)}, nu not in the image of
    x -> x^(p^e - 1).  For e | r this is W33 S_A with Q = p^e; otherwise it is the cap-(p^d+1) set with
    d = gcd(e, r)."""
    q = F.q
    m = F.mul
    P = PlaneQ(F)
    img = set(int(m[frob_pow(F, x, e), F.inv[x]]) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in img)
    S = {(0, 1, 0)}
    for x in range(q):
        fx = frob_pow(F, x, e)
        S.add(P.norm((1, x, fx)))
        S.add(P.norm((1, x, int(m[nu, fx]))))
    return P, sorted(S), nu


# ---------------------------------------------------------------- loads, tangents, pruning
def loads_idx(P, Sidx, COORD):
    L = np.zeros(P.N, dtype=np.int32)
    for s in Sidx:
        L[P.lines_through(tuple(COORD[s]))] += 1
    return L


def tangent_lines(P, L, COORD, s):
    ls = P.lines_through(tuple(COORD[s]))
    return ls[L[ls] == 1]


def prune(P, COORD, Sidx, L, order):
    """single pass greedy deletion in the given order; result is a minimal blocking set."""
    L = L.copy()
    S = set(int(s) for s in Sidx)
    for x in order:
        x = int(x)
        if x not in S:
            continue
        ls = P.lines_through(tuple(COORD[x]))
        if L[ls].min() >= 2:
            L[ls] -= 1
            S.discard(x)
    return S, L


def ess_profile(P, COORD, S, L, Eset):
    """returns (# E-points in S that are essential, # with exactly one tangent, dict point->k)"""
    kd = {}
    for e in Eset:
        if e in S:
            ls = P.lines_through(tuple(COORD[e]))
            k = int(np.sum(L[ls] == 1))
            if k:
                kd[e] = k
    return len(kd), sum(1 for v in kd.values() if v == 1), kd


# ---------------------------------------------------------------- projective maps
def mat_inv(F, B):
    M = [list(B[i]) + [int(i == j) for j in range(3)] for i in range(3)]
    for c in range(3):
        r = next((i for i in range(c, 3) if M[i][c]), None)
        if r is None:
            return None
        M[c], M[r] = M[r], M[c]
        iv = int(F.inv[M[c][c]])
        M[c] = [int(F.mul[x, iv]) for x in M[c]]
        for i in range(3):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [int(F.sub[a, F.mul[f, b]]) for a, b in zip(M[i], M[c])]
    return [row[3:] for row in M]


def mat_mul(F, A, B):
    return [[int(F.add[F.add[F.mul[A[i][0], B[0][j]], F.mul[A[i][1], B[1][j]]], F.mul[A[i][2], B[2][j]]])
             for j in range(3)] for i in range(3)]


def random_map(F, rng, src, dst):
    """random g in PGL(3,q) with g(src) = dst (src, dst coordinate triples)."""
    q = F.q
    while True:
        B = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        A = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        for i in range(3):
            B[i][1] = src[i]
            A[i][1] = dst[i]
        Bi = mat_inv(F, B)
        if Bi is None or mat_inv(F, A) is None:
            continue
        return mat_mul(F, A, Bi)


def apply_idx(P, COORD, g, Sidx):
    """apply g to the points with indices Sidx; returns index array."""
    F = P.F
    V = COORD[np.asarray(Sidx)]
    W = np.zeros_like(V)
    for i in range(3):
        acc = np.zeros(len(V), dtype=np.int64)
        for j in range(3):
            acc = F.add[acc, F.mul[g[i][j], V[:, j]]]
        W[:, i] = acc
    return P.index(P.normv(W))


# ---------------------------------------------------------------- centre profile
def centre_profile(P, COORD, O, Eidx):
    """for O not on E: dict line -> |line n E| over the q+1 lines through O, and a = (a0,a1,a2,a3)."""
    ls = P.lines_through(tuple(COORD[O]))
    Ov = np.repeat(COORD[O][None, :], len(Eidx), axis=0)
    J = cross_index(P, Ov, COORD[Eidx])
    cnt = {int(l): 0 for l in ls}
    for j in J:
        cnt[int(j)] += 1
    a = [0, 0, 0, 0]
    for v in cnt.values():
        a[v] += 1
    return cnt, a


def a0_all(P, COORD, Eidx, Olist):
    """vectorised a_0(O) (lines through O missing E) for many O; returns array of a0 and a1."""
    q = P.q
    Ecoord = COORD[Eidx]
    out0 = np.zeros(len(Olist), dtype=np.int64)
    out1 = np.zeros(len(Olist), dtype=np.int64)
    for i, O in enumerate(Olist):
        Ov = np.repeat(COORD[O][None, :], len(Eidx), axis=0)
        J = cross_index(P, Ov, Ecoord)
        _, c = np.unique(J, return_counts=True)
        out0[i] = q + 1 - len(c)
        out1[i] = int(np.sum(c == 1))
    return out0, out1


# ---------------------------------------------------------------- generalised Prop O
def conic_through(P, COORD, F, rng, O):
    """random nondegenerate conic through O: image of {(1,s,s^2)} u {(0,0,1)} under A with A(0,0,1) = O.
    Returns dict line-through-O -> the second conic point on it, and the tangent line at O."""
    q = F.q
    Ocoord = [int(c) for c in COORD[O]]
    while True:
        A = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        for i in range(3):
            A[i][2] = Ocoord[i]
        if mat_inv(F, A) is not None:
            break
    pts = [(1, s, int(F.mul[s, s])) for s in range(q)]
    G0 = np.array(pts, dtype=np.int64)
    W = np.zeros_like(G0)
    for i in range(3):
        acc = np.zeros(len(G0), dtype=np.int64)
        for j in range(3):
            acc = F.add[acc, F.mul[A[i][j], G0[:, j]]]
        W[:, i] = acc
    Gidx = P.index(P.normv(W))
    J = cross_index(P, np.repeat(COORD[O][None, :], len(Gidx), axis=0), COORD[Gidx])
    mp = {int(l): int(g) for l, g in zip(J, Gidx)}
    return mp


def prop_o_gen(P, COORD, F, rng, Tidx, t, Eidx, O, trials=1, repair=True):
    """Generalised Prop O.  Move t to O (random g, best of `trials` by #tangent images in A_1),
    S' = (gT - {O}) u E u R, R = one point of a conic through O on each tangent image missing E.
    Returns a dict of statistics and the data needed for pruning."""
    L = loads_idx(P, Tidx, COORD)
    tans = tangent_lines(P, L, COORD, t)
    k = len(tans)
    # one further point on each tangent line of t
    sec = []
    for M in tans:
        pts = P.lines_through(tuple(COORD[M]))
        sec.append(int(next(x for x in pts if x != t)))
    cnt, a = centre_profile(P, COORD, O, Eidx)
    best = None
    for _ in range(trials):
        g = random_map(F, rng, tuple(int(c) for c in COORD[t]), tuple(int(c) for c in COORD[O]))
        img = apply_idx(P, COORD, g, sec)
        J = cross_index(P, np.repeat(COORD[O][None, :], len(img), axis=0), COORD[img])
        cls = [cnt[int(j)] for j in J]
        n1 = sum(1 for c in cls if c == 1)
        n0 = sum(1 for c in cls if c == 0)
        key = (n1, -n0)
        if best is None or key > best[0]:
            best = (key, g, J, cls)
    _, g, J, cls = best
    gT = apply_idx(P, COORD, g, Tidx)
    assert O in set(int(x) for x in gT)
    Eset = set(int(e) for e in Eidx)
    S = (set(int(x) for x in gT) | Eset) - {O}
    R = set()
    miss = [int(j) for j, c in zip(J, cls) if c == 0]
    if miss and repair:
        for _ in range(50):
            mp = conic_through(P, COORD, F, rng, O)
            if all(l in mp for l in miss):
                break
        else:
            raise RuntimeError('no conic')
        R = set(mp[l] for l in miss)
        S |= R
    Sidx = np.array(sorted(S))
    L2 = loads_idx(P, Sidx, COORD)
    # Prop-O points: the E-point on each tangent image in A_1
    propO = set()
    for j, c in zip(J, cls):
        if c == 1:
            pts = set(int(x) for x in P.lines_through(tuple(COORD[int(j)])))
            e = pts & Eset
            propO |= e
    nE, nE1, _ = ess_profile(P, COORD, S, L2, Eset)
    st = dict(k=k, a=a, n1=sum(1 for c in cls if c == 1), n0=len(miss), n2=sum(1 for c in cls if c == 2),
              n3=sum(1 for c in cls if c == 3), R=len(R), size=len(S), cap=int(L2.max()), minload=int(L2.min()),
              essE=nE, essE1=nE1, gTE=len(set(int(x) for x in gT) & Eset))
    return st, S, L2, propO, set(int(x) for x in gT) - {O}, R, Eset


def prune_report(P, COORD, rng, S, L2, propO, gTset, R, Eset, orders=('rand', 'rand', 'rand', 'nonE_first',
                                                                       'E_first', 'heavy_first')):
    """several deletion orders -> list of (name, |S_min|, cap, ess E, ess E with exactly 1 tangent,
    Prop-O points still with exactly 1 tangent)."""
    res = []
    Sl = sorted(S)
    for name in orders:
        if name == 'rand':
            order = Sl[:]
            rng.shuffle(order)
        elif name == 'nonE_first':
            a = [x for x in Sl if x not in Eset]
            b = [x for x in Sl if x in Eset]
            rng.shuffle(a)
            rng.shuffle(b)
            order = a + b
        elif name == 'E_first':
            a = [x for x in Sl if x not in Eset]
            b = [x for x in Sl if x in Eset]
            rng.shuffle(a)
            rng.shuffle(b)
            order = b + a
        elif name == 'heavy_first':
            w = {x: int(L2[P.lines_through(tuple(COORD[x]))].sum()) for x in Sl}
            order = sorted(Sl, key=lambda x: (-w[x], rng.random()))
        Smin, Lm = prune(P, COORD, Sl, L2, order)
        nE, nE1, kd = ess_profile(P, COORD, Smin, Lm, Eset)
        pO1 = sum(1 for e in propO if kd.get(e, 0) == 1)
        assert all(e in kd for e in propO), 'a Prop-O point lost essentiality'
        res.append((name, len(Smin), int(Lm.max()), int(Lm.min()), nE, nE1, pO1))
    return res
