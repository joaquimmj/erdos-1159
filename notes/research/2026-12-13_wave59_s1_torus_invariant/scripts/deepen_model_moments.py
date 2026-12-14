#!/usr/bin/env python3
"""Test of Proposition B+ (deepen.md): generic-line factorial moments of H_{s,t}^{(e)}-invariant sets
for j <= 2t-1 equal the 'thinned S_t' model  j! [z^j] prod_c e_t(beta_c z),  and for j = 2t lie in the band
   model - C(2t,t) sum_{c<c'} b_c^t b_c'^t  <=  M_{2t}  <=  model + C(2t,t) sum_{c<c'} (min(b_c^t b_c'^{t-1}, b_c^{t-1} b_c'^t) - b_c^t b_c'^t).
Works over GF(q) for any q (prime: numpy; prime power: table arithmetic, small q only).
Usage: python3 deepen_model_moments.py q s t e profile seed
   profile = whole:K (K whole curves) | frac:K (K random H-orbits) | mixed:K1:K2 (K1 whole curves + K2 random orbits)
"""
import sys, random
from math import comb, factorial
import numpy as np
sys.path.insert(0, '.')
from torus_mincap import make_field


def model_moments(betas, t, J):
    # coefficients of prod_c e_t(beta z) up to z^J
    poly = np.zeros(J + 1); poly[0] = 1.0
    for b in betas:
        f = np.array([b ** i / factorial(i) if i <= t else 0.0 for i in range(J + 1)])
        poly = np.convolve(poly, f)[:J + 1]
    return [factorial(j) * poly[j] for j in range(J + 1)]


def main():
    q, s, t, e = map(int, sys.argv[1:5]); prof = sys.argv[5]; seed = int(sys.argv[6])
    rng = random.Random(seed)
    p, add, mul, neg = make_field(q)
    n = q - 1
    # generator of GF(q)^*
    def order(x):
        k, y = 1, x
        while y != 1:
            y = mul(y, x); k += 1
        return k
    g = next(x for x in range(2, q) if order(x) == n)
    pw = [1] * n
    for k in range(1, n):
        pw[k] = mul(pw[k - 1], g)
    # curves: base points (1, c) for c in reps; points (a^s, c a^t), a = g^k
    # orbit index of a = k mod e
    curves_all = list(range(1, q))
    rng.shuffle(curves_all)
    pts = {}   # (x, y) -> (curve label, class)
    parts = prof.split(':')
    chosen = []  # list of (c, set of classes)
    used = set()
    def curve_points(c):
        return [(pw[(s * k) % n], mul(c, pw[(t * k) % n]), k % e) for k in range(n)]
    # deduplicate curves (for s > 1 several c give the same curve)
    seen_pts = set()
    distinct = []
    for c in curves_all:
        cp = curve_points(c)
        key = (cp[0][0], cp[0][1])
        if key in seen_pts:
            continue
        for (x, y, _) in cp:
            seen_pts.add((x, y))
        distinct.append(c)
    if parts[0] == 'whole':
        chosen = [(c, set(range(e))) for c in distinct[:int(parts[1])]]
    elif parts[0] == 'frac':
        K = int(parts[1]); d = {}
        while sum(len(v) for v in d.values()) < K:
            c = rng.choice(distinct); d.setdefault(c, set()).add(rng.randrange(e))
        chosen = list(d.items())
    else:
        K1, K2 = int(parts[1]), int(parts[2])
        chosen = [(c, set(range(e))) for c in distinct[:K1]]
        d = {}
        rest = distinct[K1:]
        while sum(len(v) for v in d.values()) < K2:
            c = rng.choice(rest); d.setdefault(c, set()).add(rng.randrange(e))
        chosen += list(d.items())
    S = set()
    for c, B in chosen:
        for (x, y, cl) in curve_points(c):
            if cl in B:
                S.add((x, y))
    betas = [len(B) / e for c, B in chosen]
    J = 2 * t
    # loads of generic lines y = alpha x + beta
    hist = {}
    if q == p:
        xs = np.array([x for x, y in S], dtype=np.int64); ys = np.array([y for x, y in S], dtype=np.int64)
        for al in range(1, q):
            b = (ys - al * xs) % q
            cnt = np.bincount(b, minlength=q)[1:]
            u, k = np.unique(cnt, return_counts=True)
            for a_, b_ in zip(u, k):
                hist[int(a_)] = hist.get(int(a_), 0) + int(b_)
    else:
        for al in range(1, q):
            cnt = [0] * q
            for (x, y) in S:
                cnt[add(y, neg(mul(al, x)))] += 1
            for v in cnt[1:]:
                hist[v] = hist.get(v, 0) + 1
    N = n * n
    def ffm(j):
        tot = 0
        for v, k in hist.items():
            r = 1
            for i in range(j):
                r *= (v - i)
            tot += r * k
        return tot / N
    M = [ffm(j) for j in range(J + 1)]
    mod = model_moments(betas, t, J)
    lo = hi = 0.0
    for i in range(len(betas)):
        for k in range(i):
            a, b = betas[i], betas[k]
            lo += a ** t * b ** t
            hi += min(a ** t * b ** (t - 1), a ** (t - 1) * b ** t) - a ** t * b ** t
    B = comb(2 * t, t)
    mu = M[1]
    print('q=%d (s,t)=(%d,%d) e=%d profile=%s seed=%d |S0|=%d mu=%.4f curves=%d sum b^2/mu=%.3f  P(load 0)=%.4f e^-mu=%.4f'
          % (q, s, t, e, prof, seed, len(S), mu, len(betas), sum(b * b for b in betas) / max(mu, 1e-9),
             hist.get(0, 0) / N, np.exp(-mu)))
    for j in range(1, J + 1):
        extra = ''
        if j == J:
            extra = '  band [%.3f, %.3f]  %s' % (mod[j] - B * lo, mod[j] + B * hi,
                                                'IN' if mod[j] - B * lo - 1e-9 <= M[j] <= mod[j] + B * hi + 1e-9 else 'OUT')
        print('   j=%d  M_j=%10.4f  model=%10.4f  M_j/model=%.4f  mu^j=%10.4f%s' % (j, M[j], mod[j], M[j] / mod[j] if mod[j] else float('nan'), mu ** j, extra))


if __name__ == '__main__':
    main()
