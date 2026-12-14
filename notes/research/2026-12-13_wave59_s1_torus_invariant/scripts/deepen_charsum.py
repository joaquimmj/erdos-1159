#!/usr/bin/env python3
"""Direct test of the character-sum input of Theorem B (deepen.md, Lemma W).

For a prime p, coprime 1 <= s < t, curves C_c = {(a^s, c a^t)} (c in a list), a character chi of order e of F_p^*
and an exponent vector m = (m_1..m_j) attached to a sequence of curves (c_1..c_j), compute
   T = (1/n) * sum over generic lines l and ordered tuples of distinct intersection parameters a_l in C_{c_l} cap l
           of prod_l chi(a_l)^{m_l},
which equals the sum over F_p-points of the curve X_{c,j} in the proof.  Lemma W predicts
   |T - p*[m = 0 mod e]| <= (j+4) D sqrt(p),  D = prod_c (t)_{j_c},
whenever sum m_l = 0 mod e, j_c <= t, and the configuration is not degenerate (degenerate = j = 2t with two full
curves carrying exponents a, -a: then T ~ chi^a(const) * p).
Output: one line per test with T/sqrt(p) and the ratio |T - main|/(D sqrt p).
Usage: python3 deepen_charsum.py p
"""
import sys, cmath, math, itertools


def run(p):
    n = p - 1
    g = next(x for x in range(2, p) if all(pow(x, n // r, p) != 1 for r in set(f for f in range(2, n + 1) if n % f == 0 and all(f % d for d in range(2, int(f ** 0.5) + 1)))))
    ind = [0] * p
    x = 1
    for k in range(n):
        ind[x] = k
        x = x * g % p
    tests = []
    # (s, t, e, curve sequence, exponents)
    tests += [(1, 2, 4, (1, 1, 2), (1, 2, 1)), (1, 2, 4, (1, 2, 3), (1, 1, 2)),
              (1, 2, 4, (1, 1, 2, 2), (1, 1, 3, 3)),   # degenerate (a,a,-a,-a)
              (1, 2, 4, (1, 1, 2, 2), (1, 3, 1, 3)),   # not degenerate
              (1, 2, 4, (1, 1, 2, 2), (0, 0, 0, 0)),
              (1, 3, 3, (1, 1, 2), (1, 1, 1)), (2, 3, 4, (1, 1, 1, 2), (1, 1, 1, 1)),
              (1, 3, 6, (1, 1, 1, 2, 2), (1, 2, 3, 4, 2)), (2, 3, 6, (1, 1, 2, 2, 3), (1, 5, 2, 3, 1)),
              (1, 3, 6, (1, 1, 1, 2, 2, 2), (1, 1, 1, 5, 5, 5)),  # degenerate j = 2t
              (2, 5, 4, (1, 1, 2), (1, 2, 1)), (1, 4, 6, (1, 1, 2, 3), (1, 1, 1, 3))]
    for (s, t, e, cs, ms) in tests:
        if n % e:
            continue
        curves = sorted(set(cs))
        roots = {c: {} for c in curves}
        for c in curves:
            for a in range(1, p):
                at, as_ = pow(a, t, p), pow(a, s, p)
                for al in range(1, p):
                    be = (c * at - al * as_) % p
                    if be:
                        roots[c].setdefault((al, be), []).append(a)
        tot = 0j
        w = [cmath.exp(2j * math.pi * k / e) for k in range(e)]
        lines = set()
        for c in curves:
            lines |= set(roots[c].keys())
        for ln in lines:
            lists = [roots[c].get(ln, []) for c in cs]
            if any(len(L) == 0 for L in lists):
                continue
            for tup in itertools.product(*lists):
                # distinctness only matters within the same curve
                ok = True
                for i in range(len(cs)):
                    for k in range(i):
                        if cs[i] == cs[k] and tup[i] == tup[k]:
                            ok = False
                if not ok:
                    continue
                tot += w[sum(m * ind[a] for m, a in zip(ms, tup)) % e]
        T = tot / n
        j = len(cs)
        D = 1
        for c in curves:
            jc = cs.count(c)
            for i in range(jc):
                D *= (t - i)
        main = p if all(m % e == 0 for m in ms) else 0
        print('p=%d (s,t)=(%d,%d) e=%d curves=%s m=%s  T/sqrt(p)=%8.3f%+8.3fi  |T-main|/(D sqrt p)=%.3f  bound (j+4)=%d'
              % (p, s, t, e, cs, ms, T.real / p ** 0.5, T.imag / p ** 0.5, abs(T - main) / (D * p ** 0.5), j + 4))


if __name__ == '__main__':
    for p in map(int, sys.argv[1:]):
        run(p)
