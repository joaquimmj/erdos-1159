#!/usr/bin/env python3
"""Check of Lemma W (character-sum bound) and Lemma N (degenerate characters) (note.md, Section 3).

T(kappa_vec, m_vec) = sum_{gamma in F_p^*} sum_{a_vec} chi(prod_l a_l^{m_l}),
a_vec over ordered tuples of pairwise distinct intersection parameters, a_l a root in F_p^*
of P_kappa_l(a) = kappa^v a^t - kappa^u gamma^{v'} a^s - gamma^{u'}  (s v - t u = 1,
u'(t-s) - v' t = 1), chi a character of order e of F_p^*.
Lemma N: for j <= 2t the sum is "degenerate" (|T| ~ p) only if j = 2t, two full curves carry
exponents a and -a; otherwise |T| <= (j+4) D sqrt(p), D = prod (t)_{j_kappa}.
Usage: python3 charsum_lemmaN.py [p]   (default 1009)
"""
import sys, cmath, math, random, itertools
import numpy as np


def primroot(p):
    n = p - 1
    fs = [f for f in range(2, n + 1) if n % f == 0 and all(f % d for d in range(2, int(f ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, n // f, p) != 1 for f in fs):
            return g


def uv(s, t):
    for v in range(t + 1):
        if (s * v - 1) % t == 0:
            return (s * v - 1) // t, v


def uvp(s, t):
    # u'(t-s) - v' t = 1
    for up in range(t + 1):
        if (up * (t - s) - 1) % t == 0:
            return up, (up * (t - s) - 1) // t


def roots_table(p, g, s, t, kexp):
    n = p - 1
    u, v = uv(s, t)
    up, vp = uvp(s, t)
    kap = pow(g, kexp, p)
    A = np.arange(1, p, dtype=np.int64)
    At = np.array([pow(int(a), t, p) for a in A], dtype=np.int64)
    As = np.array([pow(int(a), s, p) for a in A], dtype=np.int64)
    kv = pow(kap, v % n, p)
    ku = pow(kap, u % n, p)
    tab = {}
    for gam in range(1, p):
        c1 = ku * pow(gam, vp % n, p) % p
        c0 = pow(gam, up % n, p)
        vals = (kv * At - c1 * As - c0) % p
        tab[gam] = A[vals == 0].tolist()
    return tab


def T_sum(p, g, logt, tabs, kseq, mseq, e):
    tot = 0j
    count = 0
    for gam in range(1, p):
        lists = [tabs[k][gam] for k in kseq]
        for tup in itertools.product(*lists):
            pairs = list(zip(kseq, tup))
            if len(set(pairs)) < len(pairs):
                continue
            ex = sum(m * logt[a] for m, a in zip(mseq, tup))
            tot += cmath.exp(2j * math.pi * (ex % e) / e)
            count += 1
    return tot, count


def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 1009
    g = primroot(p)
    logt = {pow(g, k, p): k for k in range(p - 1)}
    rng = random.Random(7)
    configs = [
        # (s, t, e, curve-index sequence, exponents, expected)
        (1, 2, 4, (0, 1), (1, -1), 'non-degenerate (j = t)'),
        (1, 2, 4, (0, 0, 1, 1), (1, 1, -1, -1), 'DEGENERATE (j = 2t, a, -a)'),
        (1, 2, 4, (0, 0, 1, 1), (1, -1, 1, -1), 'non-degenerate'),
        (1, 2, 4, (0, 0, 1, 1), (1, 1, 1, 1), 'non-degenerate (a = b, 2a != 0)'),
        (1, 3, 3, (0, 0, 0), (1, 1, 1), 'non-degenerate (one full curve)'),
        (1, 3, 4, (0, 0, 0, 1, 1, 1), (1, 1, 1, -1, -1, -1), 'DEGENERATE (j = 2t)'),
        (1, 3, 4, (0, 0, 0, 1, 1, 1), (1, 1, 2, -1, -1, -2), 'non-degenerate'),
        (2, 3, 4, (0, 1, 2), (1, 1, 2), 'non-degenerate (j = t)'),
        (2, 3, 4, (0, 0, 0, 1, 1, 1), (3, 3, 3, 1, 1, 1), 'DEGENERATE (j = 2t, 3 = -1 mod 4)'),
        (1, 4, 4, (0, 1, 2, 3), (1, 1, 1, 1), 'non-degenerate (j = t)'),
    ]
    tab_cache = {}
    print('p = %d, primitive root %d' % (p, g))
    for s, t, e, kseq, mseq, label in configs:
        if (p - 1) % e:
            continue
        kexps = {}
        for k in set(kseq):
            kexps[k] = rng.randrange(p - 1)
        tabs = {}
        for k, ke in kexps.items():
            key = (s, t, ke)
            if key not in tab_cache:
                tab_cache[key] = roots_table(p, g, s, t, ke)
            tabs[k] = tab_cache[key]
        Tv, cnt = T_sum(p, g, logt, tabs, kseq, mseq, e)
        j = len(kseq)
        D = 1
        for k in set(kseq):
            jk = kseq.count(k)
            D *= math.perm(t, jk)
        print('(s,t)=(%d,%d) e=%d curves=%s m=%s: #tuples=%d  |T|/p=%.3f  |T|/(D sqrt p)=%.3f  bound j+4=%d   [%s]' % (
            s, t, e, kseq, mseq, cnt, abs(Tv) / p, abs(Tv) / (D * math.sqrt(p)), j + 4, label), flush=True)


if __name__ == '__main__':
    main()
