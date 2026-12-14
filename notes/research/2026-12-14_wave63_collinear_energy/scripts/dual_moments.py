"""Dual (derived) incidence moments: for each plane point v off U, k_v = number of blocks
(3-point lines of U) through v.  sum k_v and sum k_v(k_v-1) are pinned by |L3| and the U-degrees
(every two distinct lines meet in exactly one point).  The first free moment is the
third factorial moment M3 = sum k(k-1)(k-2) (= ordered concurrent triples of blocks off U),
i.e. the derived point-line incidence energy that an SdZ/Rudnev-type bound would control.
We report R3 = M3 / (#off * lam^3), lam = mean k (Poisson normalisation), and the same for M4.
Output ../out/dual_moments.tsv"""
import glob, os
import numpy as np
from incstats import triple_system, elliptic, load, plane_points, canon, cross
R = '/home/user/erdos-1159/notes/research'


def moments(U, p, label):
    L3, op, cap = triple_system(U, p)
    Uset = set(U)
    off = np.array([q for q in plane_points(p) if q not in Uset], dtype=np.int64)
    Lvec = np.array([canon(cross(U[a], U[b], p), p) for a, b, c in L3], dtype=np.int64)
    k = ((off @ Lvec.T) % p == 0).sum(axis=1).astype(float)
    lam = k.mean()
    m2 = (k*(k-1)).sum(); m3 = (k*(k-1)*(k-2)).sum(); m4 = (k*(k-1)*(k-2)*(k-3)).sum()
    N = len(L3)
    deg = np.zeros(len(U))
    for t in L3:
        for i in t: deg[i] += 1
    conc = (deg*(deg-1)).sum()
    assert abs(m2 + conc - N*(N-1)) < 1e-6, (m2, conc, N)   # pinned identity
    return dict(label=label, p=p, n=len(U), L3=N, lam=round(lam, 3),
                R3=round(m3/(len(k)*lam**3), 3), R4=round(m4/(len(k)*lam**4), 3), kmax=int(k.max()))


rows = [moments(load(R + '/2026-12-10_wave4_fp_greentao/W4-fp-greentao/ksttg_p11_19.txt'), 11, 'STS19_exact')]
for p, a, b in [(11, 1, 1), (23, 1, 1), (31, 1, 3), (43, 1, 1), (53, 2, 3), (71, 1, 1), (101, 1, 1), (151, 1, 1), (211, 1, 1)]:
    rows.append(moments(elliptic(p, a, b), p, f'E_{a}_{b}'))
for f in sorted(glob.glob(R + '/2026-12-14_wave63_grid_truth/out/sets/A_*_s1.txt')) + \
        sorted(glob.glob(R + '/2026-12-14_wave63_grid_truth/out/sets/C1_*.txt')):
    base = os.path.basename(f); p = int(base.split('_p')[1].split('_')[0].split('.')[0])
    rows.append(moments(load(f), p, base[:-4]))
# random controls: random n-subsets of AG(2,p) with n = p, blocks = 3-point lines
rng = np.random.default_rng(1)
for p in (31, 53, 101):
    pts = [(a, b, 1) for a in range(p) for b in range(p)]
    idx = rng.choice(len(pts), size=p, replace=False)
    rows.append(moments([pts[i] for i in idx], p, 'random_n=p'))
keys = list(rows[0].keys())
with open('../out/dual_moments.tsv', 'w') as fh:
    fh.write('\t'.join(keys) + '\n')
    for r in rows:
        fh.write('\t'.join(str(r[k]) for k in keys) + '\n'); print(r)
