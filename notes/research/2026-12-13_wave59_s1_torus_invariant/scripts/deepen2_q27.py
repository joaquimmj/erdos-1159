#!/usr/bin/env python3
"""q = 9, 27, 243 (and a prime control): where Theorem B-flat and Hypothesis SR say nothing / fail.

Own GF(p^r) arithmetic (exp/log tables from a primitive polynomial found by search).
(a) Generic-line factorial moments M_1..M_4 of S = {y = x^t} u {y = -x^t} u V (t = 3, 5) versus mu^j,
    and the value of the Theorem B / B-flat error bound 5(j+4) t^j q^{-1/2} (here e = 1, tau = 0).
(b) The class-tuple dispersion test of deepen2_sr_dispersion.py (j = 3, s = 1) over GF(q).
Usage: python3 deepen2_q27.py q [q ...]
"""
import sys
import itertools
import numpy as np


def field(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    r = 1
    while p ** r < q:
        r += 1
    assert p ** r == q
    def vec_add(u, v):
        return sum((((u // p ** i) % p + (v // p ** i) % p) % p) * p ** i for i in range(r))
    if r == 1:
        g = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p - 1)}) == p - 1)
        EXP = [pow(g, k, p) for k in range(p - 1)]
    else:
        for cand in itertools.product(range(p), repeat=r):
            if cand[0] == 0:
                continue
            # x^r = -sum cand_i x^i ; multiply-by-x map on coefficient vectors
            cur = [1] + [0] * (r - 1); EXP = []
            for k in range(q - 1):
                EXP.append(sum(c * p ** i for i, c in enumerate(cur)))
                top = cur[-1]
                cur = [0] + cur[:-1]
                cur = [(cur[i] - top * cand[i]) % p for i in range(r)]
            if len(set(EXP)) == q - 1:
                break
    LOG = {v: k for k, v in enumerate(EXP)}
    ADD = np.zeros((q, q), dtype=np.int64)
    for a in range(q):
        for b in range(q):
            ADD[a, b] = vec_add(a, b)
    NEG = np.array([next(b for b in range(q) if ADD[a, b] == 0) for a in range(q)])
    def mul(a, b):
        if a == 0 or b == 0:
            return 0
        return EXP[(LOG[a] + LOG[b]) % (q - 1)]
    def pw(a, k):
        if a == 0:
            return 0
        return EXP[(LOG[a] * k) % (q - 1)]
    return p, EXP, LOG, ADD, NEG, mul, pw


def run(q):
    p, EXP, LOG, ADD, NEG, mul, pw = field(q)
    n = q - 1
    print(f"=== q = {q} (char {p}) ===")
    # (a) loads on generic lines y = A x + B (A, B != 0); torus points of S
    for t in (3, 5):
        S = set()
        for a in range(1, q):
            S.add((a, pw(a, t))); S.add((a, NEG[pw(a, t)]))
        mu = len(S) / n
        hist = {}
        for A in range(1, q):
            for B in range(1, q):
                ld = sum(1 for (x, y) in S if y == ADD[mul(A, x), B])
                hist[ld] = hist.get(ld, 0) + 1
        N = n * n
        Ms = []
        for j in range(1, 5):
            Ms.append(sum(c * np.prod([k - i for i in range(j)]) for k, c in hist.items()) / N)
        print(f" t={t}: torus pts {len(S)}, mu={mu:.3f}, generic-load hist {dict(sorted(hist.items()))}")
        print("   M_j  :", " ".join(f"{m:8.3f}" for m in Ms))
        print("   mu^j :", " ".join(f"{mu**j:8.3f}" for j in range(1, 5)))
        print("   B/B-flat bound 5(j+4)t^j/sqrt(q) * mu^j:", " ".join(f"{5*(j+4)*t**j/q**0.5*mu**j:8.0f}" for j in range(1, 5)))
    # (b) dispersion test, s = 1, j = 3, lines y = g^{v'} x + g^{u'}: use alpha = g^-1, beta = g^-1 for t = 3,
    # general: u'(t-1) - v' t = 1
    rng = np.random.default_rng(7)
    for t in (2, 3, 5):
        up = next(u for u in range(1, 4 * t) if (u * (t - 1) - 1) % t == 0)
        vp = (up * (t - 1) - 1) // t
        divs = [e for e in range(2, n + 1) if n % e == 0 and e * e <= 4000]
        acc = {e: [] for e in divs}
        for it in range(6):
            kap = rng.choice(np.arange(1, q), size=3, replace=False)
            roots = []
            for k in kap:
                R = [[] for _ in range(n)]
                for gi in range(n):
                    g = EXP[gi]
                    al, be = pw(g, vp), pw(g, up)
                    for a in range(1, q):
                        if mul(int(k), pw(a, t)) == ADD[mul(al, a), be]:
                            R[gi].append(LOG[a])
                roots.append(R)
            tups = [(x, y, z) for gi in range(n) for x in roots[0][gi] for y in roots[1][gi] for z in roots[2][gi]]
            T0 = len(tups)
            if T0 == 0:
                continue
            L = np.array(tups)
            for e in divs:
                d = (L[:, 1:] - L[:, :1]) % e
                cnt = np.bincount(d[:, 0] * e + d[:, 1], minlength=e * e).astype(float)
                mean = T0 / e ** 2
                acc[e].append((cnt.var() / mean, np.abs(cnt - mean).max() / np.sqrt(mean), mean))
        for e in divs:
            if acc[e]:
                a = np.array(acc[e])
                print(f" dispersion t={t} e={e:3d}: mean N {a[:,2].mean():7.1f}  Var/mean {a[:,0].mean():7.2f}  maxdev/sqrt(mean) {a[:,1].mean():6.2f}")


for q in map(int, sys.argv[1:]):
    run(q)
