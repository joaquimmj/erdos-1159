# Explicit search for exact shape-B sets in PG(2,3^r): A = {(x, x^3)} ∪ {(x, c x^3 + d x + e)} (two points per column),
# S = A ∪ I, I ⊂ slope points chosen optimally, R = (0:1:0) ∉ S.  Reports parameter triples giving a (1..4)-set with
# |I| = 2 (eps = 0, R tangent-free) or |I| in [1,4].
import sys, numpy as np
from gf import GF
q = int(sys.argv[1]); F = GF(q); A = np.array(F.add); M = np.array(F.mul); X = np.arange(q)
cube = M[M[X, X], X]
hits = []
for c in range(1, q):
    for d in range(q):
        for e in range(q):
            g = A[A[M[c, cube], M[d, X]], e]
            if np.any(g == cube): continue
            ok = True; I_need = []; I_allow = []
            for m in range(q):
                negmx = F.neg  # b = y - m x
                bf = A[cube, np.array(F.neg)[M[m, X]]]; bg = A[g, np.array(F.neg)[M[m, X]]]
                Fm = np.bincount(np.concatenate([bf, bg]), minlength=q)
                if Fm.max() > 4 or (Fm.min() == 0 and Fm.max() == 4): ok = False; break
                if Fm.min() == 0: I_need.append(m)
                elif Fm.max() <= 3: I_allow.append(m)
            if not ok: continue
            k_lo, k_hi = len(I_need), len(I_need) + len(I_allow)
            if k_lo <= 4 and k_hi >= 1:
                hits.append((c, d, e, len(I_need), len(I_allow)))
print(f"q={q}: {len(hits)} parameter triples (c,d,e) admit I; with |I|=2 possible:",
      sum(1 for h in hits if h[3] <= 2 <= h[3] + h[4]))
print(hits[:10])
