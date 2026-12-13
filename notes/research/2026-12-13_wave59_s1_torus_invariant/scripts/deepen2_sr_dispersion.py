#!/usr/bin/env python3
"""Numerical test of Hypothesis SR_j (deepen2.md 4): square-root cancellation over class tuples.

Setting: p prime, 1 <= s < t, gcd(s,t)=1; curves  C_kappa = {(kappa^u a^s, kappa^v a^t) : a in F_p^*}
(canonical base point, s v - t u = 1); lines l0(gamma): y = gamma^v' x + gamma^u' (u'(t-s) - v' t = 1).
For j distinct curves kappa_1..kappa_j and each gamma, take all ordered j-tuples of intersection points
(one per curve, parameter a_l) and record the class tuple (log a_l - log a_1)_{l>=2} mod e.
N(b) = number of (gamma, tuple) with class tuple b in Z_e^{j-1}.  Mean = T0 / e^{j-1}.
Weil (pointwise, Lemma W) only gives |N(b) - mean| <= ~ (j+4) t^j sqrt(p).
SR_j predicts |N(b) - mean| = O_{t,j}(sqrt(mean)), i.e. a dispersion index Var/mean = O(1) uniformly in e.
Control: the same root structure with every root's log replaced by an independent uniform value.
Output: per e, the mean over random curve tuples of Var/mean (actual, control) and of max|N-mean|/sqrt(mean),
and the Weil scale (j+4) t^j sqrt(p) / sqrt(mean) for comparison.
Usage: python3 deepen2_sr_dispersion.py p s t j ntuples
"""
import sys
import numpy as np

p, s, t, j, ntup = (int(a) for a in sys.argv[1:6])
n = p - 1
rng = np.random.default_rng(12345)
g = next(g for g in range(2, p) if all(pow(g, n // q, p) != 1 for q in {d for d in range(2, n + 1) if n % d == 0 and all(d % r for r in range(2, int(d ** .5) + 1))}))
LOG = np.zeros(p, dtype=np.int64)
x = 1
for k in range(n):
    LOG[x] = k
    x = x * g % p


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    d, x1, y1 = egcd(b, a % b)
    return d, y1, x1 - (a // b) * y1


# s v - t u = 1
_, A, B = egcd(s, t)          # A s + B t = 1  -> v = A, u = -B
v, u = A, -B
# u'(t-s) - v' t = 1
_, A2, B2 = egcd(t - s, t)    # A2 (t-s) + B2 t = 1 -> u' = A2, v' = -B2
up, vp = A2, -B2
gam = np.arange(1, p, dtype=np.int64)
al = np.array([pow(int(c), vp % n, p) for c in gam], dtype=np.int64)
be = np.array([pow(int(c), up % n, p) for c in gam], dtype=np.int64)
a_all = np.arange(1, p, dtype=np.int64)
as_ = np.array([pow(int(a), s, p) for a in a_all], dtype=np.int64)
at_ = np.array([pow(int(a), t, p) for a in a_all], dtype=np.int64)


def roots_by_gamma(kappa):
    X0 = pow(kappa, u % n, p); Y0 = pow(kappa, v % n, p)
    xs = X0 * as_ % p; ys = Y0 * at_ % p            # points of the curve, indexed by a
    out = [[] for _ in range(n)]
    CH = 400
    for i0 in range(0, n, CH):
        val = (ys[None, :] - (al[i0:i0 + CH, None] * xs[None, :]) % p - be[i0:i0 + CH, None]) % p
        gi, ai = np.nonzero(val == 0)
        for G, Aa in zip(gi, ai):
            out[i0 + G].append(int(a_all[Aa]))
    return out


divs = [e for e in range(2, n + 1) if n % e == 0 and e ** (j - 1) <= 4000]
res = {e: [] for e in divs}
for it in range(ntup):
    kap = rng.choice(np.arange(1, p), size=j, replace=False)
    R = [roots_by_gamma(int(k)) for k in kap]
    tuples = []
    for G in range(n):
        lists = [R[l][G] for l in range(j)]
        if any(len(L) == 0 for L in lists):
            continue
        grids = np.meshgrid(*[np.array(L) for L in lists], indexing='ij')
        tuples.append(np.stack([gr.ravel() for gr in grids], axis=1))
    tup = np.concatenate(tuples)
    lg = LOG[tup]                                  # (T0, j)
    # control: independent uniform logs per (curve, root parameter)
    ctrl_tables = [dict() for _ in range(j)]
    lgc = np.empty_like(lg)
    for l in range(j):
        uniq = np.unique(tup[:, l])
        tab = dict(zip(uniq.tolist(), rng.integers(0, n, size=len(uniq)).tolist()))
        lgc[:, l] = [tab[a] for a in tup[:, l].tolist()]
    T0 = len(tup)
    for e in divs:
        stats = []
        for L in (lg, lgc):
            d = (L[:, 1:] - L[:, :1]) % e
            key = np.zeros(T0, dtype=np.int64)
            for c in range(j - 1):
                key = key * e + d[:, c]
            cnt = np.bincount(key, minlength=e ** (j - 1)).astype(float)
            mean = T0 / e ** (j - 1)
            stats += [cnt.var() / mean, np.abs(cnt - mean).max() / np.sqrt(mean)]
        res[e].append(stats + [T0])

print(f"p={p} (s,t)=({s},{t}) j={j} tuples={ntup}  [curves kappa random distinct, canonical base points]")
print(f"{'e':>4s} {'mean N':>8s} {'disp':>7s} {'disp_ctl':>8s} {'maxdev/sqrt':>11s} {'ctl':>6s} {'Weil/sqrt':>9s}")
for e in divs:
    a = np.array(res[e])
    mean = a[:, 4].mean() / e ** (j - 1)
    weil = (j + 4) * t ** j * np.sqrt(p) / np.sqrt(mean)
    print(f"{e:4d} {mean:8.1f} {a[:,0].mean():7.2f} {a[:,2].mean():8.2f} {a[:,1].mean():11.2f} {a[:,3].mean():6.2f} {weil:9.0f}")
