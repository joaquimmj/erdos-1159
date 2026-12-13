"""F_3-linear additive ansatz for pencil-uniform sets at R = (0:1:0), q = 3^h.

S = {(x, F(x))} u {(x, G(x) + c)} u I,   F, G F_3-linear maps F_q -> F_q (= F_q-span of x, x^3, ..., x^{3^{h-1}}),
I subset of slopes on l_inf (R = vertical direction not in S).  Every column x = const has 2 points iff
c not in Im(G - F); this forces G - F singular, i.e. F(x0) = G(x0) for some x0 != 0; after (x,y) -> (x/x0, y)
and a shear, F(1) = G(1) = 0 (normalisation N).  The constant of F is removed by y -> y - a.

Per slope m (Lemma A of the memo): line y = m x + t meets graph F in |ker(F - m)| or 0 points, and the
load-<=4 condition forces dim ker(F - m) <= 1 for all m ("F scattered"); then with
M_F = {m : F - m singular}, M_G likewise:
  m in M_F ^ M_G (symmetric difference)  ->  m not in I;
  m in M_F & M_G  -> Im(F - m) = Im(G - m) =: W_m, c not in W_m, and m in I;
  m outside M_F | M_G -> free (load 2 or 3).
U2 = pencil at R uniform of load 2 = |I| = 2.  B0(k) = |I| = k.

usage: python3 additive.py h [kmax]       (h = 2: q = 9, h = 3: q = 27, h = 4: q = 81 (long))
Writes a JSON summary to stdout; with env DUMP=file, writes every solution (F-values, G-values, c, I) as jsonl.
"""
import sys, os, json, itertools, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF

h = int(sys.argv[1]); kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 4
F_ = GF(3, h); q = F_.q
add, mul, sub, inv, D = F_.add, F_.mul, F_.sub, F_.inv, F_.D
X = np.arange(q)
basis = [3 ** i for i in range(h)]          # 1, t, t^2, ... (digit vectors e_i)


def linmap(imgs):
    """values of the F_3-linear map with e_i -> imgs[i]"""
    v = np.zeros(q, dtype=np.int64)
    for i, b in enumerate(imgs):
        b2 = add[b, b]
        col = np.where(D[:, i] == 1, b, np.where(D[:, i] == 2, b2, 0))
        v = add[v, col]
    return v


def analyse(v):
    """return None if not scattered, else (Mmask as bool array, images dict m -> frozenset bitmask int)"""
    r = mul[v[1:], inv[1:]]
    cnt = np.bincount(r, minlength=q)
    if cnt.max() > 2:
        return None
    Mset = np.nonzero(cnt)[0]
    W = {}
    for m in Mset:
        img = np.unique(sub[v, mul[m, X]])
        W[int(m)] = sum(1 << int(z) for z in img)
    return Mset, W


# enumerate scattered maps with F(1) = 0 (i.e. e_0 -> 0)
maps = []
for imgs in itertools.product(range(q), repeat=h - 1):
    v = linmap((0,) + imgs)
    a = analyse(v)
    if a is not None:
        Mset, W = a
        mm = 0
        for m in Mset:
            mm |= 1 << int(m)
        maps.append((imgs, v, mm, W))
nmaps = len(maps)
sys.stderr.write(f"q={q}: scattered maps with F(1)=0: {nmaps} of {q**(h-1)}\n")

full = (1 << q) - 1
counts = {k: 0 for k in range(1, kmax + 1)}           # solutions (F, G, c, I) per k
pair_hist = {}                                         # |M_F & M_G| histogram over all scattered pairs
pairs_ok = 0
dump = open(os.environ["DUMP"], "w") if os.environ.get("DUMP") else None
masks = np.array([m[2] for m in maps], dtype=object)
for i, (fi, fv, fm, fW) in enumerate(maps):
    for j, (gi, gv, gm, gW) in enumerate(maps):
        inter = fm & gm
        ni = bin(inter).count("1")
        pair_hist[ni] = pair_hist.get(ni, 0) + 1
        if ni > kmax:
            continue
        ok = True
        forb = 0
        mm = inter
        while mm:
            m = (mm & -mm).bit_length() - 1
            mm &= mm - 1
            if fW[m] != gW[m]:
                ok = False
                break
            forb |= fW[m]
        if not ok:
            continue
        # c must avoid every W_m (m in intersection); also c not in Im(G-F) (implied: Im(G-F) <= W_0)
        cs = [c for c in range(q) if not (forb >> c & 1)]
        if not cs:
            continue
        pairs_ok += 1
        free = [m for m in range(q) if not ((fm | gm) >> m & 1)]
        base = [m for m in range(q) if inter >> m & 1]
        for k in range(max(1, ni), kmax + 1):
            nJ = math.comb(len(free), k - ni)
            counts[k] += nJ * len(cs)
            if dump and nJ:
                for J in itertools.combinations(free, k - ni):
                    for c in cs:
                        dump.write(json.dumps({"F": [int(t) for t in fv], "G": [int(t) for t in gv], "c": c,
                                               "I": base + list(J)}) + "\n")
print(json.dumps({"q": q, "scattered_maps_F1_0": nmaps, "pairs_compatible": pairs_ok,
                  "solutions_by_k": counts, "intersection_hist": dict(sorted(pair_hist.items()))}))
