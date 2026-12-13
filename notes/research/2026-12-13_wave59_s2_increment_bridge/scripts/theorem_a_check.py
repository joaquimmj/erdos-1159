"""N2: numerical illustration of Theorem A (random (1..C)-sets are far from every group-invariant set),
plus the same overlap statistics on stored prime witnesses.
For a set S: loads (min, max); max_{g != 1} |S cap gS| over (i) a full Singer group (FFT autocorrelation),
(ii) the full coordinate split torus (2-D FFT on torus points, plus |S cap triangle|),
(iii) all elations/homologies with axis z = 0 and centre (0:0:1) or on z = 0 (x -> x + t z etc.),
(iv) 20000 uniformly random elements of PGL(3,p).
d1_lower = |S| (1 - 1/2 - maxov/|S|) is then a lower bound for d_1(S,H) for every subgroup H (|H| >= 2)
of the groups scanned (for (iv) only a sample)."""
import sys, numpy as np
from pgp import points, index_vec, loads, singer, singer_D
rng = np.random.default_rng(2026)
out = []
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

def overlap_stats(p, Sidx, nrand=20000):
    P = points(p); N = len(P)
    s = np.zeros(N, dtype=bool); s[Sidx] = True
    L = loads(p, Sidx, P)
    res = {'size': len(Sidx), 'Lmin': int(L.min()), 'Lmax': int(L.max())}
    # (i) Singer
    idx, pos, M = singer(p)
    ss = s[idx].astype(float)
    ac = np.rint(np.fft.ifft(np.abs(np.fft.fft(ss)) ** 2).real)
    res['singer'] = int(ac[1:].max())
    # (ii) torus
    n = p - 1
    g = next(a for a in range(2, p) if len({pow(a, k, p) for k in range(n)}) == n)
    POW = np.array([pow(g, k, p) for k in range(n)])
    T = s[(POW[:, None] * p + POW[None, :]).ravel()].reshape(n, n).astype(float)
    ac2 = np.rint(np.fft.ifft2(np.abs(np.fft.fft2(T)) ** 2).real); ac2[0, 0] = -1
    tri = int(s.sum() - T.sum())
    res['torus'] = int(ac2.max()) + tri
    # (iii) elations / homologies of a few types, all parameters
    best = 0
    Q = P[Sidx]
    mats = []
    for t in range(1, p):
        mats.append(np.array([[1, 0, t], [0, 1, 0], [0, 0, 1]]))   # elation, axis x... (translation)
        mats.append(np.array([[1, t, 0], [0, 1, 0], [0, 0, 1]]))   # elation, centre (1:0:0), axis z... 
        if t > 1:
            mats.append(np.array([[t, 0, 0], [0, 1, 0], [0, 0, 1]]))  # homology
    for G in mats:
        img = index_vec(p, (Q @ G.T) % p)
        best = max(best, int(s[img].sum()))
    res['persp'] = best
    # (iv) random PGL elements
    best = 0
    for _ in range(nrand):
        while True:
            G = rng.integers(0, p, (3, 3))
            if round(np.linalg.det(G)) % p: break
        img = index_vec(p, (Q @ G.T) % p)
        v = int(s[img].sum())
        if v > best: best = v
    res['randPGL'] = best
    mo = max(res['singer'], res['torus'], res['persp'], res['randPGL'])
    res['max_over/|S|'] = round(mo / len(Sidx), 3)
    res['d1_lower/p'] = round(len(Sidx) * (0.5 - mo / len(Sidx)) / p, 2)
    return res

def random_set(p, kappa, seed):
    r = np.random.default_rng(seed)
    N = p * p + p + 1
    return np.nonzero(r.random(N) < kappa / p)[0]

pr('# Random sets, kappa = 3 ln p (Theorem A regime); C(p) = observed max load')
for p in (31, 61, 101, 151):
    for seed in (1, 2):
        S = random_set(p, 3 * np.log(p), seed)
        r = overlap_stats(p, S, nrand=20000 if p <= 101 else 5000)
        pr('p=%d seed=%d %s  (Lmax/ln p = %.2f)' % (p, seed, r, r['Lmax'] / np.log(p)))

def read_witness(path, p):
    V = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'): continue
        a = [int(x) for x in line.split()]
        if len(a) == 3: V.append(a)
    return np.unique(index_vec(p, np.array(V)))

pr('# Stored prime witnesses (homogeneous-coordinate files)')
for path, p in (('../../../../results/q7_cap4.txt', 7), ('../../../../results/q11_cap4.txt', 11),
                ('../../../../results/q13_cap5.txt', 13), ('../../../../results/q13_cap5_illes_pisinger24.txt', 13),
                ('../../../../results/q17_cap5.txt', 17), ('../../../../results/q19_cap5.txt', 19)):
    try:
        S = read_witness(path, p)
    except Exception as e:
        pr(path, 'unreadable', e); continue
    r = overlap_stats(p, S)
    pr('%s p=%d %s' % (path.split('/')[-1], p, r))
open('../out/theorem_a_check.txt', 'w').write('\n'.join(out) + '\n')
