"""Point-profile LP coupled to the moment SDP.
Fix x0 (all points equivalent after symmetrisation). sigma = [x0 in S].
Profile pi = (m1..m4): # lines through x0 with load k.  f[sigma, pi] = P(x0 status sigma, profile pi).
For each 'shape' (multiset of k_i >= 1, sum <= kmax): C_shape(pi) = # sets U of S minus x0 meeting distinct lines through x0
in k_i points.  E[1{sigma} C_shape] = moment expression in y.
"""
import itertools, math, numpy as np
from collections import Counter
from orbits import orbit_size, true_moments

def all_types(m, maxn=5):
    """complete list of orbit representatives of point sets of size <= maxn (excluding sets with >cap collinear)."""
    reps = {0: [frozenset()], 1: [frozenset([0])]}
    allr = {}
    for n in range(1, maxn + 1):
        prev = reps[n - 1]
        cur = {}
        for T in prev:
            for x in range(m.N):
                if x in T: continue
                U = T | {x}
                if m.is_zero(U): continue
                k = m.cn(U)
                if k not in cur: cur[k] = U
        reps[n] = list(cur.values())
    out = {}
    for n in range(0, maxn + 1):
        for T in reps[n]:
            out[m.t(T)] = T
    return out

def shape_wrt(m, t, U):
    pl = m.pl
    c = Counter()
    for u in U:
        c[pl.lineAB(t, u)] += 1
    return tuple(sorted(c.values()))

def shape_count(shape, m_vec, sigma):
    """# ways: injective assignment of parts to lines through x0, prod C(r_L, k_i), / automorphisms.
    m_vec[v] = # lines with load v (v=1..4); r = v - sigma."""
    j = len(shape)
    tot = 0
    vals = [v for v in range(1, 5) if m_vec[v] > 0]
    for phi in itertools.product(vals, repeat=j):
        cnt = Counter(phi)
        w = 1
        for v, c in cnt.items():
            w *= math.perm(m_vec[v], c)
        if w == 0: continue
        for k, v in zip(shape, phi):
            w *= math.comb(v - sigma, k)
            if w == 0: break
        tot += w
    aut = 1
    for k, c in Counter(shape).items(): aut *= math.factorial(c)
    assert tot % aut == 0
    return tot // aut

def profiles(q, s, sigma):
    out = []
    target = s + q * sigma
    for m1 in range(q + 2):
        for m2 in range(q + 2 - m1):
            for m3 in range(q + 2 - m1 - m2):
                m4 = q + 1 - m1 - m2 - m3
                if m1 + 2 * m2 + 3 * m3 + 4 * m4 == target:
                    out.append((0, m1, m2, m3, m4))
    return out

def shapes(maxsize, maxpart):
    out = []
    def rec(rem, maxk, cur):
        if cur: out.append(tuple(sorted(cur)))
        for k in range(min(rem, maxk), 0, -1):
            rec(rem - k, k, cur + [k])
    rec(maxsize, maxpart, [])
    return sorted(set(out))

def coupling(m, s, kmax=4, types=None):
    """returns extra_keys, extra_eq list (dict rows)"""
    q, N = m.p, m.N
    if types is None: types = all_types(m, kmax + 1)
    osz = {k: orbit_size(m, T) for k, T in types.items()}
    # moment-side counts
    # A1[shape][tau] = # U with shape wrt x0, {x0} u U of type tau  = |tau| * #{t in T: shape_t(T-t)=shape} / N
    # A0[shape][tau] = # U (x0 not in U) with shape wrt x0, U of type tau = |tau| * #{t notin T: shape_t(T)=shape}/N
    A1, A0 = {}, {}
    for k, T in types.items():
        if len(T) == 0: continue
        for t in T:
            sh = shape_wrt(m, t, T - {t})
            if len(T) - 1 <= kmax and len(T) >= 2:
                A1.setdefault(sh, {}); A1[sh][k] = A1[sh].get(k, 0) + 1
        if len(T) <= kmax:
            for t in range(N):
                if t in T: continue
                sh = shape_wrt(m, t, T)
                A0.setdefault(sh, {}); A0[sh][k] = A0[sh].get(k, 0) + 1
    def scale(dct):
        out = {}
        for k, a in dct.items():
            v = osz[k] * a
            assert (v % N) == 0, (k, v, N)
            out[k] = v // N
        return out
    A1 = {sh: scale(d) for sh, d in A1.items()}
    A0 = {sh: scale(d) for sh, d in A0.items()}
    P1 = profiles(q, s, 1); P0 = profiles(q, s, 0)
    keys = [('f', 1, pi) for pi in P1] + [('f', 0, pi) for pi in P0]
    eqs = []
    one = m.cn([0]); empty = m.cn([])
    # totals
    eqs.append(m.add({('f', 1, pi): 1 for pi in P1}, {one: -1}))
    eqs.append(m.add({('f', 0, pi): 1 for pi in P0}, {empty: -1, one: 1}))
    for sh in shapes(kmax, 3):
        row = {('f', 1, pi): shape_count(sh, pi, 1) for pi in P1}
        row = {k: v for k, v in row.items() if v}
        rhs = A1.get(sh, {})
        eqs.append(m.add(row, rhs, -1))
    for sh in shapes(kmax, 4):
        row = {('f', 0, pi): shape_count(sh, pi, 0) for pi in P0}
        row = {k: v for k, v in row.items() if v}
        # sum_U y(U) - y(U+x0) ; y(U+x0) terms: U with x0 in closure -> shape wrt x0 inside T=U+x0 : that's A1 with sh
        rhs = m.add(A0.get(sh, {}), A1.get(sh, {}) if max(sh) <= 3 else {}, -1)
        eqs.append(m.add(row, rhs, -1))
    return keys, eqs, types
