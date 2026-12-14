"""q = 81: min |sq & phi(sq)| over phi(s) = (a s + b)/(c s + d) in PGL(2,81), a in {0,1}, excluding the
degenerate phi with phi(sq) = sq or phi(sq) & sq = {} (diagonal / antidiagonal).  Compare with the Weil bound
(q - 2 sqrt q - 10)/4 = 13.25 of memo Prop W.  Infinity is encoded as q."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
F = GF(3, 4); q = 81; A, M, inv = F.add, F.mul, F.inv
sq = np.array(sorted(set(int(M[x, x]) for x in range(1, q))))
isq = np.zeros(q + 1, bool); isq[sq] = True
best = None; spec = {}
for a in (0, 1):
    for b in range(q):
        for c in range(q):
            d = np.arange(q)
            det = A[M[a, d], F.neg[M[b, c]]]
            d = d[det != 0]
            num = A[M[a, sq], b][None, :].repeat(len(d), 0)
            den = A[M[c, sq][None, :], d[:, None]]
            img = np.where(den == 0, q, M[num, inv[den]])
            cnt = isq[img].sum(1)
            degenerate = (cnt == len(sq)) | ((cnt == 0) & ~(img == 0).any(1) & ~(img == q).any(1))
            for v in cnt[~degenerate]:
                spec[int(v)] = spec.get(int(v), 0) + 1
print(json.dumps({"q": q, "spectrum_nondegenerate": dict(sorted(spec.items())), "weil_lower_bound": (q - 18 - 10) / 4}))
