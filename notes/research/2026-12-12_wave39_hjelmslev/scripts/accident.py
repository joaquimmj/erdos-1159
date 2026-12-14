"""Random point sets with small dim H^1: how often is ob = 0 ?  Model: ob behaves like a
uniform element of H^1, so P(ob=0 | dim H^1 = h) ~ p^-h, unless the rich configuration is
forced in characteristic 0 (Pappus/Desargues-type theorems, char-0 rigid configurations).
usage: python3 accident.py > ../data/accident.txt"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hj import *
for p in (11, 13, 17, 19, 23):
    F = GF(p)
    allp = [(x, y, 1) for x in range(p) for y in range(p)] + [(1, m, 0) for m in range(p)] + [(0, 1, 0)]
    rng = random.Random(p)
    n = int(round(4.4 * math.sqrt(p)))
    tab = {}
    for it in range(500):
        pts = rng.sample(allp, n)
        st = obstruction(F, pts, want_rank=True)
        h = st.get("dimH1_Fq", 0)
        # rank deficiency of J beyond PGL3: H^0 - 8
        h0x = 2 * n - st.get("rankJ_Fp", 0) - 8 if st["eqs"] else None
        key = (h, h0x)
        z = tab.setdefault(key, [0, 0])
        z[0] += 1
        z[1] += st["ob_zero"]
    keys = sorted(k for k in tab if k[0] in (1, 2, 3))
    print("p=%d n=%d: " % (p, n) + "  ".join("h1=%d,h0-8=%d: ob=0 in %d/%d (%.3f; p^-h=%.3f)" % (k[0], k[1], tab[k][1], tab[k][0], tab[k][1] / tab[k][0], p ** -k[0]) for k in keys), flush=True)
