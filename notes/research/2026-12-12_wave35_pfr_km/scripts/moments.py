"""Third load moment vs 3-AP count: is the 3-AP deviation of a witness explained by its collinear-triple count?
For each witness: T3 = sum over affine lines of k(k-1)(k-2) (ordered collinear triples), heuristic 3-AP
prediction T3/(q-2) (q prime), observed 3-AP count, and random-set mean of T3/(q-2)."""
import json, glob
import numpy as np
from ff import Plane
from tests import fourier_stats

rng = np.random.default_rng(5)
for f in sorted(glob.glob("../data/set_q*_C*_s*.json"), key=lambda s: int(s.split('_q')[1].split('_')[0])):
    d = json.load(open(f)); q = d["q"]
    if q in (9, 27):
        continue
    PL = Plane(q)
    Sb = np.zeros(PL.n, bool); Sb[d["points"]] = True
    L = PL.loads(Sb); linf = int(np.argmin(L))
    pts, _ = PL.affine_part(d["points"], linf)
    P = np.array(pts)
    def T3(P):
        t = 0
        for m in range(q):
            k = np.bincount((P[:, 1] - m * P[:, 0]) % q, minlength=q)
            t += np.sum(k * (k - 1) * (k - 2))
        k = np.bincount(P[:, 0], minlength=q); t += np.sum(k * (k - 1) * (k - 2))
        return t
    t = T3(P); ap = fourier_stats(PL.F, pts)[1]
    rt, ra = [], []
    for _ in range(20):
        idx = rng.choice(q * q, len(pts), replace=False)
        R = np.stack([idx // q, idx % q], 1)
        rt.append(T3(R)); ra.append(fourier_stats(PL.F, [tuple(r) for r in R])[1])
    print(f"q={q} C={d['C']} N={len(pts)}: T3/rand={t/np.mean(rt):.3f}  ap3/rand={ap/np.mean(ra):.3f}  ap3/(T3/(q-2))={ap/(t/(q-2)):.3f}")
