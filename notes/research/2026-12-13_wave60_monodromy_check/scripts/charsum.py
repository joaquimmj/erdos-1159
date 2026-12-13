"""Independent check of Lemma W (character-sum bounds) and Lemma N (classification of the bad
characters), by computing ALL character sums T(c, m) for given curve patterns at a prime p.

T(c, m) = sum_{gamma in F_p^*} sum_{a} chi(prod_l a_l^{m_l}), a = ordered tuple of pairwise distinct
roots in F_p^* (a_l a root of P_{kappa_{c_l}} on the section line l0(gamma)), chi of exact order e.
Computed for all m in Z_e^j at once by a j-dimensional DFT of the histogram of (ind a_l mod e)_l.

Lemma N predicts: for m != 0 with sum m = 0 (mod e), the Kummer sum is degenerate (|T| ~ p) iff
j = 2t, two curves are full, m = a on the roots of one and -a on the other (a != 0); then
T = chi^a(const) * #tuples.  Lemma W predicts |T| <= (j+4) D sqrt(p) otherwise, D = prod (t)_{j_c}.

usage: python3 charsum.py  (stdout)
"""
import itertools, math, random
import numpy as np


def prim_root(p):
    fac = [f for f in range(2, p) if (p - 1) % f == 0 and all(f % g for g in range(2, int(f ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def egcd(a, b):
    if b == 0:
        return (1, 0)
    x, y = egcd(b, a % b)
    return (y, x - (a // b) * y)


def setup(p, s, t):
    g = prim_root(p)
    n = p - 1
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for i in range(n):
        ind[x] = i
        x = x * g % p
    X, Y = egcd(t - s, t)          # (t-s) X + t Y = 1
    up, vp = X, -Y                 # u'(t-s) - v' t = 1
    X, Y = egcd(s, t)
    v, u = X, -Y                   # s v - t u = 1
    assert up * (t - s) - vp * t == 1 and s * v - t * u == 1
    return g, ind, up, vp, u, v


def roots_table(p, s, t, kappa, g, up, vp, u, v):
    """list over gamma = g^i (i = 0..p-2) of the roots a in F_p^* of P_kappa (as array)."""
    n = p - 1
    a = np.arange(1, p, dtype=np.int64)
    at = np.array([pow(int(x), t, p) for x in a], dtype=np.int64)
    as_ = np.array([pow(int(x), s, p) for x in a], dtype=np.int64)
    A = pow(kappa, v % n, p)
    res = []
    for i in range(n):
        gam = pow(g, i, p)
        B = (-pow(gam, vp % n, p) * pow(kappa, u % n, p)) % p
        C = (-pow(gam, up % n, p)) % p
        val = (A * at + B * as_ + C) % p
        res.append(a[val == 0])
    return res


def tuples_hist(roots_by_curve, pattern, ind, e):
    """histogram over Z_e^j of (ind a_l mod e) for ordered tuples of distinct roots."""
    j = sum(pattern)
    H = np.zeros((e,) * j, dtype=np.int64)
    ntup = 0
    n = len(roots_by_curve[0])
    for i in range(n):
        per = []
        ok = True
        for c, jc in enumerate(pattern):
            r = roots_by_curve[c][i]
            if len(r) < jc:
                ok = False
                break
            per.append(list(itertools.permutations([int(ind[x]) % e for x in r], jc)))
        if not ok:
            continue
        for combo in itertools.product(*per):
            idx = tuple(x for part in combo for x in part)
            H[idx] += 1
            ntup += 1
    return H, ntup


def predicted_degenerate(pattern, t, m, e):
    j = sum(pattern)
    if j != 2 * t:
        return False
    full = [c for c, jc in enumerate(pattern) if jc == t]
    if len(full) != 2 or len(pattern) != 2:
        return False
    a = m[:t]
    b = m[t:]
    return len(set(a)) == 1 and len(set(b)) == 1 and a[0] != 0 and (a[0] + b[0]) % e == 0


def main():
    rng = random.Random(7)
    configs = [
        # p, s, t, e, pattern
        (3001, 1, 2, 3, (2, 2)), (3001, 1, 2, 4, (2, 2)), (3001, 1, 2, 6, (2, 1, 1)),
        (3001, 1, 2, 5, (2, 2)), (4001, 1, 2, 8, (2, 2)),
        (3001, 1, 3, 3, (3, 3)), (3001, 2, 3, 3, (3, 3)), (3001, 1, 3, 4, (3, 2)), (3001, 2, 3, 2, (3, 3)),
        (3001, 1, 3, 3, (3,)), (3001, 2, 3, 6, (2, 1)), (3001, 1, 3, 5, (1, 1, 1)),
        (3001, 1, 4, 3, (4,)), (3001, 3, 4, 3, (2, 2)), (3001, 1, 4, 2, (4, 4)),
        (3001, 2, 5, 3, (3, 2)), (3001, 1, 5, 2, (5,)),
    ]
    print(f"{'p':>5} {'(s,t)':>6} {'e':>2} {'pattern':>10} {'D':>5} | {'#m':>5} {'|T0-p|/(D sqrtp)':>16} "
          f"{'max nondeg |T|/(D sqrtp)':>24} {'#deg pred':>9} {'#|T|>p/2':>8} {'deg |T|/#tup (min..max)':>24} agree")
    for (p, s, t, e, pattern) in configs:
        assert (p - 1) % e == 0
        g, ind, up, vp, u, v = setup(p, s, t)
        n = p - 1
        # random distinct kappas, half of them non-squares (for s = 2 these are not s-th powers)
        kap_logs = rng.sample(range(n), len(pattern))
        kaps = [pow(g, L, p) for L in kap_logs]
        roots = [roots_table(p, s, t, K, g, up, vp, u, v) for K in kaps]
        # identity: sum_gamma #roots = p - 2 for each curve
        for c in range(len(pattern)):
            assert sum(len(x) for x in roots[c]) == p - 2
        H, ntup = tuples_hist(roots, pattern, ind, e)
        j = sum(pattern)
        D = math.prod(math.perm(t, jc) for jc in pattern)
        # T(m) = sum_r H(r) zeta^{m.r} = e^j * ifftn(H) (with exp(+2 pi i m r / e))
        T = np.fft.ifftn(H) * (e ** j)
        sq = math.sqrt(p)
        maxnd, ndeg_pred, nbig, agree = 0.0, 0, 0, True
        degratios = []
        nm = 0
        for m in itertools.product(range(e), repeat=j):
            if sum(m) % e != 0 or not any(m):
                continue
            nm += 1
            val = abs(T[m])
            pred = predicted_degenerate(pattern, t, m, e)
            big = val > p / 2
            ndeg_pred += pred
            nbig += big
            if pred != big:
                agree = False
            if pred:
                degratios.append(val / ntup)
            else:
                maxnd = max(maxnd, val / (D * sq))
        T0 = T[(0,) * j].real
        dr = f"{min(degratios):.4f}..{max(degratios):.4f}" if degratios else "-"
        print(f"{p:5d} {f'({s},{t})':>6} {e:2d} {str(pattern):>10} {D:5d} | {nm:5d} {abs(T0 - p) / (D * sq):16.3f} "
              f"{maxnd:24.3f} {ndeg_pred:9d} {nbig:8d} {dr:>24} {agree}", flush=True)


if __name__ == "__main__":
    main()
