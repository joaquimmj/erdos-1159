"""The 21-point Hesse configuration (9 flexes of x^3+y^3+z^3 and the 12 vertices of the
4 inflection triangles) in PG(2,p), p = 1 mod 3: line loads and ob.  Also the Klein
21-point check of q11_cap4 is by profile only (28 three-lines, 21 four-lines)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hj import *
for p in (7, 13, 19, 31, 37):
    F = GF(p)
    w = next(a for a in range(2, p) if pow(a, 3, p) == 1)
    cub = [1, w, w * w % p]
    flex = []
    for c in cub:
        flex += [(0, 1, (-c) % p), ((-c) % p, 0, 1), (1, (-c) % p, 0)]
    vert = [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [(1, a, b) for a in cub for b in cub]
    S = sorted(set(flex + vert))
    P, _ = normalise(F, np.array(S))
    ll = line_loads(F, P)
    st = obstruction(F, S, want_rank=True)
    print("p=%d |S|=%d loads hist=%s blocking=%s  rich hist=%s ob_zero=%s dimH1=%s" % (
        p, len(S), ll.tolist(), ll[0] == 0, st["hist"], st["ob_zero"], st.get("dimH1_Fq")))
