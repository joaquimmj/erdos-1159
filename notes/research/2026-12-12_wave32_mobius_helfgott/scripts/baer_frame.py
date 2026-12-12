# q = 9: Baer subplane pi0 = PG(2,3), with A, B (not in pi0) on one extended Baer line.
# Then M is a permutation matrix of a map sigma: F_9 -> F_9 (in frame coordinates), and
#  - sigma is "additive up to affine changes": sigma(x+y)+sigma(0) = sigma(x)+sigma(y);
#  - sigma is not affine (not Moebius); graph loads take values in {0,1,3} (F_3-sublines).
# Contrast at prime p: Lemma 5 of memo (a function F_p -> F_p with sigma(x+y)+sigma(0) =
# sigma(x)+sigma(y) is affine), so the same frame picture forces a full line.
import numpy as np
from pg import PG
from mobius import Frame, PGL2

G = PG(9); F = G.F
S = [i for i, v in enumerate(G.P) if all(c < 3 for c in v)]
inS = np.zeros(G.N, bool); inS[S] = True
rng = np.random.default_rng(0)
# a Baer line: line whose dual coords are in F_3 meets pi0 in 4 points
baer_lines = [l for l in range(G.N) if inS[G.Lpts[l]].sum() == 4]
res = []
for trial in range(5):
    l = baer_lines[rng.integers(len(baer_lines))]
    outs = [p for p in G.Lpts[l] if not inS[p]]
    A, B = rng.choice(outs, 2, replace=False)
    cand = [m for m in range(G.N) if not G.I[m, A] and not G.I[m, B]]
    l0 = cand[rng.integers(len(cand))]; O = G.meet(l, l0)
    U = [p for p in G.Lpts[l0] if p != O][rng.integers(9)]
    fr = Frame(G, int(A), int(B), int(l0), int(U)); M = fr.matrix(S)[:9, :9]
    perm = M.sum(1).tolist() == [1] * 9 and M.sum(0).tolist() == [1] * 9
    sig = M.argmax(1)
    add = all(F.add[sig[F.add[x, y]], sig[0]] == F.add[sig[x], sig[y]] for x in range(9) for y in range(9))
    H = PGL2(F); H.build_index(); T = H.act()
    borel = np.nonzero(T[:, 9] == 9)[0]
    loads = np.array([sum(M[x, T[g, x]] for x in range(9)) for g in borel])
    affine = (loads == 9).any()
    res.append((perm, add, affine, sorted(set(loads.tolist())), np.bincount(loads).tolist()))
    print(f'trial {trial}: M permutation matrix: {perm}; sigma additive-up-to-affine: {add}; '
          f'sigma affine: {affine}; graph loads over Borel: values {sorted(set(loads.tolist()))} counts {np.bincount(loads).tolist()}')
