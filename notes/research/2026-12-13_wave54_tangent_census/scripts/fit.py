"""Pre-registered model selection (../out/PREREGISTRATION.txt) on ../out/census_ilp.tsv.
Models per prime: M0 y=a, M1 y=a+b log p, M2 y=a+b sqrt p; leave-one-prime-out RMSE; prime-block
bootstrap (2000) for the slope.  Also the free-set coverage rule.  Usage: python3 fit.py > ../out/fit.txt"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
hdr = None
for l in open(os.path.join(HERE, '..', 'out', 'census_ilp.tsv')):
    f = l.rstrip('\n').split('\t')
    if l.startswith('#'):
        hdr = [h.lstrip('#') for h in f]
        continue
    rows.append(dict(zip(hdr, f)))


def lo(v):
    return int(v.split('..')[0])


# repaired M free-set bounds (greedy_bounds.py), same row order as census_ilp.tsv
fb = os.path.join(HERE, '..', 'out', 'free_bounds.tsv')
if os.path.exists(fb):
    rep = [l.rstrip('\n').split('\t') for l in open(fb) if not l.startswith('#')]
    assert len(rep) == len(rows)
    for d, r in zip(rows, rep):
        assert r[0] == d['p'] and r[2] == d['M_s']
        for j, K in enumerate([3, 4, 5, 6, 7, 8]):
            d['M_free%d' % K] = r[3 + j]

# a K-free set is K'-free for K' >= K, so the true maximum is monotone in K; time-limited CP-SAT runs
# (status F, possibly with no incumbent = 0) are replaced by the running maximum of lower bounds.
for d in rows:
    for X in 'TM':
        run = 0
        for K in [3, 4, 5, 6, 7, 8]:
            c = '%s_free%d' % (X, K)
            a, b = lo(d[c]), int(d[c].split('..')[-1])
            run = max(run, a)
            d[c] = str(run) if run >= b else '%d..%d' % (run, b)


def hi(v):
    return int(v.split('..')[-1])


def design(p, m):
    if m == 0:
        return np.ones((len(p), 1))
    g = np.log(p) if m == 1 else np.sqrt(p)
    return np.column_stack([np.ones(len(p)), g])


def fitm(p, y, m):
    X = design(p, m)
    c, *_ = np.linalg.lstsq(X, y, rcond=None)
    return c


def loo(p, y, m):
    e = []
    for i in range(len(p)):
        msk = np.arange(len(p)) != i
        c = fitm(p[msk], y[msk], m)
        e.append(y[i] - design(p[i:i + 1], m) @ c)
    return float(np.sqrt(np.mean(np.square(e))))


def boot(p, y, m, B=2000, seed=54):
    r = np.random.default_rng(seed)
    bs = []
    for _ in range(B):
        i = r.integers(0, len(p), len(p))
        if len(set(p[i])) < 3:
            continue
        bs.append(fitm(p[i], y[i], m)[1])
    return np.percentile(bs, [2.5, 97.5])


def select(p, y, label):
    p = np.asarray(p, float)
    y = np.asarray(y, float)
    if len(set(p)) < 4:
        print('%-46s n=%d: too few primes' % (label, len(p)))
        return None
    r = [loo(p, y, m) for m in range(3)]
    c = [fitm(p, y, m) for m in range(3)]
    ci = [None, boot(p, y, 1), boot(p, y, 2)]
    grow = [m for m in (1, 2) if r[m] <= 0.9 * r[0] and c[m][1] > 0 and ci[m][0] > 0]
    if not grow:
        verdict = 'M0 (no detectable growth)'
    elif len(grow) == 2 and abs(r[1] / r[2] - 1) < 0.05:
        verdict = 'GROWING, rate undetermined (M1~M2)'
    else:
        verdict = 'M%d' % min(grow, key=lambda m: r[m])
    print('%-46s n=%2d | LOO-RMSE M0 %.3f M1 %.3f M2 %.3f | M0 a=%.2f | M1 %.2f%+.3f log p, b CI [%.3f, %.3f] |'
          ' M2 %.2f%+.4f sqrt p, b CI [%.4f, %.4f] | -> %s'
          % (label, len(p), r[0], r[1], r[2], c[0][0], c[1][0], c[1][1], ci[1][0], ci[1][1],
             c[2][0], c[2][1], ci[2][0], ci[2][1], verdict))
    return verdict


byp = {}
for d in rows:
    byp.setdefault(int(d['p']), []).append(d)
P = sorted(byp)
print('# %d distinct sets at %d primes (p = %d..%d)' % (len(rows), len(P), P[0], P[-1]))
print('# primary: per-prime MIN over sets, minimal subsets M')
for stat in ['M_min', 'M_p10', 'M_med']:
    for agg, fn in [('min', min), ('median', lambda v: float(np.median(v)))]:
        for cut, lab in [(0, 'all p'), (50, 'p>=50')]:
            ps = [p for p in P if p >= cut]
            ys = [fn([float(d[stat]) for d in byp[p]]) for p in ps]
            select(ps, ys, '%s per-prime %s, %s' % (stat, agg, lab))
for stat in ['M_min', 'M_p10', 'M_med']:
    ps = [p for p in P if p <= 700]
    ys = [min(float(d[stat]) for d in byp[p]) for p in ps]
    select(ps, ys, '%s per-prime min, p<=700 (robustness)' % stat)
print('# secondary: stored sets T, essential points only (k>=1)')
for stat in ['Te_min', 'Te_p10', 'Te_med']:
    ys = [min(float(d[stat]) for d in byp[p]) for p in P]
    select(P, ys, '%s per-prime min, all p' % stat)
print('# sensitivity: Singer-orbit sets only (one value per set)')
sg = [d for d in rows if d['family'] == 'singer']
for stat in ['M_min', 'M_p10', 'M_med']:
    select([int(d['p']) for d in sg], [float(d[stat]) for d in sg], '%s singer only' % stat)
print('# sensitivity: excluding Singer and krmu (orbit-uniform k)')
for stat in ['M_min', 'M_p10', 'M_med']:
    ps = [p for p in P if any(d['family'] not in ('singer', 'krmu') for d in byp[p])]
    ys = [min(float(d[stat]) for d in byp[p] if d['family'] not in ('singer', 'krmu')) for p in ps]
    select(ps, ys, '%s per-prime min, non-Singer/krmu' % stat)

print()
print('# free-set coverage: best witness per prime, max K-free set (exact unless lower..upper), as fraction of p')
print('# rule: Prop F_K covers if best >= p/20 at a majority of primes p >= 100')
for X in ['T', 'M']:
    for K in [3, 4, 5, 6, 7, 8]:
        col = '%s_free%d' % (X, K)
        big = [p for p in P if p >= 100]
        cov = [p for p in big if max(lo(d[col]) for d in byp[p]) >= p / 20]
        und = [p for p in big if max(lo(d[col]) for d in byp[p]) < p / 20 <= max(hi(d[col]) for d in byp[p])]
        print('%s K=%d: covered at %d/%d primes p>=100 (undecided by ILP bounds: %d) -> %s; covered primes: %s'
              % (X, K, len(cov), len(big), len(und), 'COVERS' if len(cov) > len(big) / 2 else 'does not cover',
                 ' '.join(map(str, cov))))
print('# descriptive (not pre-registered): coverage of M_free8 >= p/20 by range of p')
for a, b in [(100, 200), (200, 300), (300, 400), (400, 2000)]:
    big = [p for p in P if a <= p < b]
    for K in [3, 6, 8]:
        cov = [p for p in big if max(lo(d['M_free%d' % K]) for d in byp[p]) >= p / 20]
        print('  p in [%d,%d): K=%d covered %d/%d' % (a, b, K, len(cov), len(big)))
print()
print('# per-prime table (best witness = max T_free8 lower bound; min of M_p10 over sets)')
print('# p nsets | minM_min minM_p10 minM_med | max over sets of M_free3..8 / T_free3..8 (lower bounds) | families')
for p in P:
    ds = byp[p]
    print('%4d %2d | %2d %2d %2d | M %s | T %s | %s' % (
        p, len(ds), min(int(d['M_min']) for d in ds), min(int(d['M_p10']) for d in ds),
        min(int(d['M_med']) for d in ds),
        ' '.join('%3d' % max(lo(d['M_free%d' % K]) for d in ds) for K in range(3, 9)),
        ' '.join('%3d' % max(lo(d['T_free%d' % K]) for d in ds) for K in range(3, 9)),
        ','.join(sorted(set(d['family'][:12] for d in ds)))))

print()
print('# Lemma V check (standard equations): n_1 >= [s(q+s) - (C+2)s(q+1) + 2C(q^2+q+1)]/(C-1), on stored T')
print('# columns: p C s sigma=s/p n1 bound n1/bound(if bound>0) | sets with bound > 0 (C<=5, or sigma outside window)')
viol = 0
pos = 0
for d in rows:
    p, C, s = int(d['p']), int(d['C']), int(d['s'])
    n1 = round(float(d['T_mean']) * s)
    b = (s * (p + s) - (C + 2) * s * (p + 1) + 2 * C * (p * p + p + 1)) / (C - 1)
    if n1 < b - 0.005 * s - 1:  # T_mean is stored with 2 decimals
        viol += 1
    if b > 0:
        pos += 1
        if C >= 6 or p >= 100:
            print('%4d %d %4d %.2f %6d %9.1f %.2f' % (p, C, s, s / p, n1, b, n1 / b))
print('# violations: %d (must be 0); sets with positive bound: %d of %d' % (viol, pos, len(rows)))
