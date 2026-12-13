"""Additive ansatz, scalable version (h = 3, 4): minimum of |M_F & M_G| over compatible pairs.

F, G scattered F_3-linear, F(1) = G(1) = 0, Im F = Im G (necessary: m = 0 lies in M_F & M_G and needs
Im(F - 0) = Im(G - 0); memo Lemma A).  Pairs (F, G) ~ (bF, bG) (y-scaling, b in F_q^*) and Frobenius
conjugation; F runs over orbit representatives, G over all maps with the same image.
For every pair with |M_F & M_G| <= 4 the full condition (Im(F-m) = Im(G-m) for all common m, some c avoiding
all W_m) is tested.  usage: additive_h.py h
"""
import sys, os, json, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF

h = int(sys.argv[1]); F_ = GF(3, h); q = F_.q
D = F_.D                                   # q x h digits
enc = 3 ** np.arange(h)
mul, inv, sub = F_.mul, F_.inv, F_.sub
X = np.arange(q)
# digit vectors of candidate images
allimg = D  # q x h
results = {}
scat_vals = []
batch = []


def flush(batch):
    B = np.array(batch)                     # n x (h-1) image indices for e_1..e_{h-1}
    n = len(B)
    # V[n, x] digits = sum_{i>=1} D[x,i] * digits(B[:, i-1])
    Vd = np.zeros((n, q, h), dtype=np.int64)
    for i in range(1, h):
        Vd += D[None, :, i, None] * allimg[B[:, i - 1]][:, None, :]
    V = ((Vd % 3) * enc).sum(-1)            # n x q values
    R = mul[V[:, 1:], inv[1:][None, :]]     # ratios
    Rs = np.sort(R, axis=1)
    bad = (Rs[:, 2:] == Rs[:, :-2]).any(axis=1)
    return V[~bad]


for imgs in itertools.product(range(q), repeat=h - 1):
    batch.append(imgs)
    if len(batch) == 20000:
        scat_vals.append(flush(batch)); batch = []
if batch:
    scat_vals.append(flush(batch))
V = np.concatenate(scat_vals)
N = len(V)
sys.stderr.write(f"q={q}: scattered maps with F(1)=0: {N}\n")
# direction masks and image key
Mmask = np.zeros((N, q), dtype=bool)
R = mul[V[:, 1:], inv[1:][None, :]]
for j in range(q - 1):
    Mmask[np.arange(N), R[:, j]] = True
imgkey = np.zeros(N, dtype=object)
for n in range(N):
    imgkey[n] = frozenset(np.unique(V[n]).tolist())
# canonical representatives under (F -> bF) and Frobenius: key = min over group of value tuple
fro = F_.frob
seen = set(); reps = []
index = {tuple(v): i for i, v in enumerate(V.tolist())}
for n in range(N):
    if n in seen:
        continue
    reps.append(n)
    v = V[n]
    for b in range(1, q):
        w = mul[b, v]
        for _ in range(h):
            # Frobenius conjugation: (phi F phi^-1)(x) = F(x^{1/3})^3 ; as value vector: w'[x^3] = w[x]^3
            w2 = np.zeros(q, dtype=np.int64); w2[fro] = fro[w]; w = w2
            j = index.get(tuple(w.tolist()))
            if j is not None:
                seen.add(j)
sys.stderr.write(f"orbit representatives: {len(reps)}\n")
groups = {}
for n in range(N):
    groups.setdefault(imgkey[n], []).append(n)
hist = {}
cand = 0; good = 0
Mf = Mmask.astype(np.float32)


def images(v, m):
    return frozenset(np.unique(sub[v, mul[m, X]]).tolist())


for r in reps:
    G = np.array(groups[imgkey[r]])
    inter = (Mf[G] @ Mf[r]).astype(int)
    for t, c in zip(*np.unique(inter, return_counts=True)):
        hist[int(t)] = hist.get(int(t), 0) + int(c)
    for j in G[inter <= 4]:
        cand += 1
        common = np.nonzero(Mmask[r] & Mmask[j])[0]
        if all(images(V[r], m) == images(V[j], m) for m in common):
            forb = set().union(*[images(V[r], m) for m in common])
            if len(forb) < q:
                good += 1
print(json.dumps({"q": q, "scattered_F1_0": N, "reps": len(reps),
                  "intersection_hist_over_rep_x_sameimage_pairs": dict(sorted(hist.items())),
                  "pairs_with_intersection_le4": cand, "pairs_passing_all_conditions": good}))
