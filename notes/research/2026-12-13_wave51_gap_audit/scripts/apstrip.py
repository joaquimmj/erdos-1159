"""PK-AP check: for any g: F_p -> Z and any k, the mean over all k-APs (c, lambda != 0) of
(sum_{i<k} h(c+i*lambda))^2, h = g - mean(g), equals k*V - k(k-1)*V/(p-1) where V = mean(h^2)
(exact, uses that (c,l) -> (c+il, c+jl) is a bijection onto pairs x != y for i != j mod p).
Also reports the max normalised AP-strip deviation for witnesses vs a within-class shuffle null."""
import sys, numpy as np
sys.path.insert(0, '.')
from plane import PG2, read_homog
R = '../../'
cases = [(13, R + '2026-12-12_wave32_mobius_helfgott/data/q13_cap5.txt'),
         (17, R + '2026-12-12_wave32_mobius_helfgott/data/q17_cap5.txt'),
         (19, R + '2026-12-12_wave32_mobius_helfgott/data/q19_cap5.txt'),
         (23, '../../../../drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt')]
rng = np.random.default_rng(7)
def classes(P, S):
    """load functions of the p+1 parallel classes w.r.t. the line z = 0 (points (0,1,m),(0,0,1))."""
    q = P.q; x = P.loads(S); out = []
    # affine lines y = m x + c  <->  line coords (c, m, -1) ; vertical x = c <-> (c, -1, 0)
    for m in range(q):
        out.append(np.array([x[P.index((c, m, q - 1))] for c in range(q)]))
    out.append(np.array([x[P.index((c, q - 1, 0))] for c in range(q)]))
    return out
def apstats(g, k):
    p = len(g); h = g - g.mean(); V = (h ** 2).mean()
    idx = (np.arange(p)[:, None, None] + np.arange(1, p)[None, :, None] * np.arange(k)[None, None, :]) % p
    sums = h[idx].sum(-1)
    return (sums ** 2).mean(), k * V - k * (k - 1) * V / (p - 1), np.abs(sums).max() / np.sqrt(k * V * (p - k) / (p - 1))
for q, path in cases:
    P = PG2(q); S = read_homog(P, path); x = P.loads(S)
    gs = classes(P, S)
    for k in (4, (q - 1) // 2):
        m2 = [apstats(g, k) for g in gs]
        err = max(abs(a - b) for a, b, _ in m2)
        zmax = max(c for _, _, c in m2)
        null = []
        for _ in range(100):
            null.append(max(apstats(rng.permutation(g), k)[2] for g in gs))
        print(f"p={q} s={len(S)} loads[{x.min()},{x.max()}] k={k}: identity max|err|={err:.2e}  "
              f"max z={zmax:.2f}  null median={np.median(null):.2f} (5%,95%)=({np.percentile(null,5):.2f},{np.percentile(null,95):.2f})")
