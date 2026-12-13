"""Check the linearised SG families in PG(2,p^r):
 affine   G_p = {(x, x^p, 1)}            : q points, lines meet in 0, 1 or p points   (SG-free for p >= 3)
 project. Phi = {(x : x^p : x^{p^2})}     : (q-1)/(p-1) points, lines meet in 0, 1, p+1  (r >= 3)."""
import sys
sys.dont_write_bytecode = True
from pg2 import GF, norm, spectrum, line_loads
from collections import Counter
for p, r in [(3, 2), (3, 3), (5, 2), (2, 3), (3, 1), (7, 1)]:
    F = GF(p, r)
    G = sorted({norm(F, (x, F.pw(x, p), 1)) for x in range(F.q)})
    print(f"q={F.q:3d} affine graph |G|={len(G):3d} spectrum(lines with >=2 pts)={spectrum(F, G)} "
          f"all-line loads={dict(Counter(line_loads(F, G).tolist()))}")
    if r >= 3:
        Ph = sorted({norm(F, (x, F.pw(x, p), F.pw(x, p * p))) for x in range(1, F.q)})
        print(f"        projective Phi |Phi|={len(Ph):3d} spectrum={spectrum(F, Ph)} all-line loads={dict(Counter(line_loads(F, Ph).tolist()))}")
