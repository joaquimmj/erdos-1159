#!/usr/bin/env python3
"""Group families of this note (generators as 3x3 matrices over GF(q), point action v -> M v).

  dg:m:s:t:X[:j]  cyclic diagonal group H = <diag(w^s, w^t, 1)>, w of order m, m | q-1, plus an optional normalising
                  coordinate permutation X: '-' none, 'sw' (x<->y), 'xz' (x<->z), 'yz' (y<->z), 'cy' (x->y->z->x),
                  's3' (all permutations); for a transposition, j adds the twist diag(g^j,1,1)-type: generator
                  pi * diag(g^j, 1, 1) (g primitive), allowed only when (pi D)^2 lies in H.
                  dg:(q-1)/e:1:r:- is the index-e subgroup of K_r ("chi-twisted" K_r for e = 2): its orbits on
                  {xy != 0} are the pairs (c = y/x^r, class of x mod e-th powers). The p = 41 light-pencil witness of
                  W47-light-pencil-c6 is invariant under dg:20:1:3:- .
  gl2t:d:e        q prime only: mixed torus mu_d < F_{q^2}^* (blockdiag(M^((q^2-1)/d), 1), M a Singer cycle of
                  GL(2,q)) extended by the twisted Frobenius u -> zeta * u^q with zeta = M^e (e = -1: no extension).
                  The extension is a group of order 2d iff zeta^(q+1) lies in mu_d.  e = 0 is gl2:d:1 of W47.
"""
from math import gcd
import itertools

PERMS = {'sw': (1, 0, 2), 'xz': (2, 1, 0), 'yz': (0, 2, 1), 'cy': (2, 0, 1), 'cy2': (1, 2, 0)}


def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]


def pmat(pi):
    """permutation matrix sending coordinate i to position pi[i]."""
    M = [[0] * 3 for _ in range(3)]
    for i in range(3): M[pi[i]][i] = 1
    return M


def subgroup(m, s, t):
    return frozenset(((k * s) % m, (k * t) % m) for k in range(m))


def perm_exp(H, m, pi):
    """image of the exponent set (a, b, 0) under the coordinate permutation pi, normalised to last coordinate 0."""
    out = set()
    for a, b in H:
        v = [a, b, 0]; w = [0, 0, 0]
        for i in range(3): w[pi[i]] = v[i]
        out.add(((w[0] - w[2]) % m, (w[1] - w[2]) % m))
    return frozenset(out)


def canon(H, m):
    best = None
    for pi in itertools.permutations(range(3)):
        k = tuple(sorted(perm_exp(H, m, pi)))
        if best is None or k < best: best = k
    return best


def lemmaP_ok(m, s, t, C):
    return gcd(s, m) <= C and gcd(t, m) <= C and gcd((s - t) % m, m) <= C


def mat_mul(F, A, B):
    return [[F_sum(F, [F.mul[A[i][k]][B[k][j]] for k in range(3)]) for j in range(3)] for i in range(3)]


def F_sum(F, xs):
    s = 0
    for x in xs: s = F.add[s][x]
    return s


def dg_gens(F, m, s, t, X='-', j=None):
    w = F.root(m)
    g = [[[F.pw(w, s), 0, 0], [0, F.pw(w, t), 0], [0, 0, 1]]]
    if X == '-': return g
    if X == 's3':
        return g + [pmat(PERMS['sw']), pmat(PERMS['cy'])]
    P = pmat(PERMS[X])
    if j is not None:
        D = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        # twist on the first coordinate moved by the transposition
        i0 = [i for i in range(3) if PERMS[X][i] != i][0]
        D[i0][i0] = F.pw(F.prim, j)
        P = mat_mul(F, P, D)
    return g + [P]


def enum_dg(q, C, maxorb=1500, minorb=8, mmin=None, twists=True):
    """list of dg specs at q (classes up to coordinate permutation), Lemma-P admissible, estimated orbit count in
    [minorb, maxorb]."""
    N = q * q + q + 1
    out = []
    for m in divisors(q - 1):
        if m < 2 or (mmin and m < mmin): continue
        est = N / m
        if est > maxorb or est < minorb: continue
        seen = set()
        for s in range(m):
            for t in range(m):
                if gcd(gcd(s, t), m) != 1: continue
                if not lemmaP_ok(m, s, t, C): continue
                H = subgroup(m, s, t)
                if len(H) != m: continue
                key = canon(H, m)
                if key in seen: continue
                seen.add(key)
                s0, t0 = key[1] if key[0] == (0, 0) else key[0]
                # pick a generator of the canonical set
                for a, b in key:
                    if len(subgroup(m, a, b)) == m and subgroup(m, a, b) == frozenset(key):
                        s0, t0 = a, b; break
                Hc = frozenset(key)
                out.append(f'dg:{m}:{s0}:{t0}:-')
                norm = [X for X, pi in PERMS.items() if perm_exp(Hc, m, pi) == Hc]
                for X in norm:
                    if X == 'cy2': continue
                    out.append(f'dg:{m}:{s0}:{t0}:{X}')
                    if twists and X in ('sw', 'xz', 'yz'):
                        e = (q - 1) // m
                        # (pi D)^2 = diag(l, l, 1) up to positions; need exponent (j, j) of g in H
                        for j in range(1, q - 1):
                            if j % e: continue
                            a = j // e
                            pi = PERMS[X]
                            i0 = [i for i in range(3) if pi[i] != i]
                            v = [0, 0, 0]
                            for i in i0: v[i] = a
                            ex = ((v[0] - v[2]) % m, (v[1] - v[2]) % m)
                            if ex in Hc and a % m != 0:
                                out.append(f'dg:{m}:{s0}:{t0}:{X}:{j}')
                if 's3' not in out[-1] and 'sw' in norm and 'cy' in norm:
                    out.append(f'dg:{m}:{s0}:{t0}:s3')
    return out


def singer_gl2(q):
    """(a, b, M) with x^2 - a x - b primitive over F_q (q prime); M companion matrix [[0, b], [1, a]]."""
    def mul(X, Y):
        return [[(X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % q, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % q],
                [(X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % q, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % q]]
    def pw(X, e):
        R = [[1, 0], [0, 1]]
        while e:
            if e & 1: R = mul(R, X)
            X = mul(X, X); e >>= 1
        return R
    n = q * q - 1
    pf = [r for r in range(2, n + 1) if n % r == 0 and all(r % u for u in range(2, int(r ** .5) + 1))]
    for a in range(q):
        for b in range(1, q):
            M = [[0, b], [1, a]]
            if pw(M, n) == [[1, 0], [0, 1]] and all(pw(M, n // r) != [[1, 0], [0, 1]] for r in pf):
                return a, b, M, mul, pw
    raise ValueError


def gl2t_gens(q, d, e):
    a, b, M, mul, pw = singer_gl2(q)
    n = q * q - 1
    X = pw(M, n // d)
    g = [[[X[0][0], X[0][1], 0], [X[1][0], X[1][1], 0], [0, 0, 1]]]
    if e >= 0:
        Fr = [[1, a], [0, q - 1]]  # Frobenius in basis (1, theta), column convention (as W47 mygroups.py)
        Z = mul(pw(M, e), Fr)
        g.append([[Z[0][0], Z[0][1], 0], [Z[1][0], Z[1][1], 0], [0, 0, 1]])
    return g


def enum_gl2t(q, C):
    """admissible (h <= C, d/h <= C) mixed-torus orders d, with all twisted-Frobenius classes e."""
    out = []
    n = q * q - 1
    for d in divisors(n):
        h = gcd(d, q - 1)
        if d < 2 or h > C or d // h > C: continue
        g = gcd(n // d, q - 1)
        es = [e for e in range(g) if (e * (q + 1)) % (n // d) == 0]
        out.append(f'gl2t:{d}:-1')
        out += [f'gl2t:{d}:{e}' for e in es]
    return out


def gens_for(F, spec):
    t = spec.split(':')
    if t[0] == 'dg':
        m, s, tt = int(t[1]), int(t[2]), int(t[3])
        X = t[4] if len(t) > 4 else '-'
        j = int(t[5]) if len(t) > 5 else None
        return dg_gens(F, m, s, tt, X, j)
    if t[0] == 'gl2t':
        return gl2t_gens(F.q, int(t[1]), int(t[2]))
    raise ValueError(spec)
