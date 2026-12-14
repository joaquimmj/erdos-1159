"""Diagnostics for q = 27: for the pairs with |M_F & M_G| = 4 (the minimum), why do they fail?
Counts: pairs with Im F != Im G; pairs failing Im(F-m) = Im(G-m) at another common m; pairs where the W_m cover F_q."""
import sys, os, itertools, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
F_ = GF(3, 3); q = 27
add, mul, sub, inv, D = F_.add, F_.mul, F_.sub, F_.inv, F_.D
X = np.arange(q)
def linmap(imgs):
    v = np.zeros(q, dtype=np.int64)
    for i, b in enumerate(imgs):
        b2 = add[b, b]
        v = add[v, np.where(D[:, i] == 1, b, np.where(D[:, i] == 2, b2, 0))]
    return v
maps = []
for imgs in itertools.product(range(q), repeat=2):
    v = linmap((0,) + imgs)
    r = mul[v[1:], inv[1:]]
    if np.bincount(r, minlength=q).max() <= 2:
        M = sorted(set(r.tolist()))
        W = {m: frozenset(np.unique(sub[v, mul[m, X]]).tolist()) for m in M}
        maps.append((v, set(M), W))
from collections import Counter
why = Counter(); hist_same_image = Counter()
for (fv, fM, fW) in maps:
    for (gv, gM, gW) in maps:
        I = fM & gM
        if fW[0] == gW[0]:
            hist_same_image[len(I)] += 1
        if len(I) != 4:
            continue
        if fW[0] != gW[0]:
            why["Im F != Im G"] += 1; continue
        badm = [m for m in I if fW[m] != gW[m]]
        if badm:
            why[f"image mismatch at {len(badm)} common slopes"] += 1; continue
        cover = set().union(*[fW[m] for m in I])
        why["W_m cover F_q" if len(cover) == q else "OK"] += 1
print(json.dumps({"n_scattered": len(maps), "hist_|M_F&M_G|_given_ImF=ImG": dict(sorted(hist_same_image.items())),
                  "failure_reasons_at_|I|=4": dict(why)}))
