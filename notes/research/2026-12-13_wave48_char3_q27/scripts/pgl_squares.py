"""(1) Every direction set M_F (F scattered F_3-linear on F_q, F(1)=0) is a PGL(2,q)-image of the set of nonzero
squares (as point sets of PG(1,q)) -- checked at q = 9, 27.
(2) Spectrum of |sq & phi(sq)| over phi in PGL(2,q), and the subset with phi(sq) != sq, nu*sq (Weil regime).
Point encoding of PG(1,q): m in F_q is (1:m), q stands for (0:1) = infinity."""
import sys, os, itertools, json
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
h = int(sys.argv[1]); F = GF(3, h); q = F.q; A, M, inv, D = F.add, F.mul, F.inv, F.D
def apply(a, b, c, d, m):          # (1:m) -> (a + b m : c + d m) as m' = (c + d m)/(a + b m)
    if m == q:
        u, v = b, d
    else:
        u, v = int(A[a, M[b, m]]), int(A[c, M[d, m]])
    return q if u == 0 else int(M[v, inv[u]])
sq = frozenset(int(M[x, x]) for x in range(1, q))
imgs = set(); spec = Counter()
for a, b, c, d in itertools.product(range(q), repeat=4):
    if A[M[a, d], F.neg[M[b, c]]] == 0:
        continue
    im = frozenset(apply(a, b, c, d, m) for m in sq)
    imgs.add(im)
    if im != sq and not (im <= set(range(1, q)) and not (im & sq)):
        spec[len(sq & im)] += 1
# direction sets of scattered maps with F(1)=0
def linmap(imgs_):
    v = np.zeros(q, dtype=np.int64)
    for i, bb in enumerate(imgs_):
        v = A[v, np.where(D[:, i] == 1, bb, np.where(D[:, i] == 2, A[bb, bb], 0))]
    return v
nsc = 0; inimg = 0
for im_ in itertools.product(range(q), repeat=h - 1):
    v = linmap((0,) + im_)
    r = M[v[1:], inv[1:]]
    if np.bincount(r, minlength=q).max() <= 2:
        nsc += 1
        inimg += frozenset(r.tolist()) in imgs
print(json.dumps({"q": q, "distinct_PGL_images_of_squares": len(imgs), "scattered_F1_0": nsc,
                  "of_which_PGL_image_of_squares": inimg,
                  "spectrum_|sq & phi(sq)|_nondegenerate_phi": dict(sorted(spec.items()))}))
