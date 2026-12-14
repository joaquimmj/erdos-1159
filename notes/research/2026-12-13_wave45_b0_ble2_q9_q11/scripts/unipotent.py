"""For each orbit representative: does Stab(S) contain a nontrivial element u = (x, y) -> (x + c, y + m x + d)
(unipotent, fixes R and the line ell'_inf) for SOME line ell' through R taken as ell_inf (charts: identity and
tau_c, c in F_q, from stabR.py)?  usage: unipotent.py q orbits.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gf import GF
from stabR import tau


def apply(F, pts, c, m, d):
    q = F.q
    out = []
    for t in pts:
        if t < q * q:
            x, y = divmod(t, q)
            out.append(F.add[x][c] * q + F.add[F.add[y][F.mul[m][x]]][d])
        else:
            m0 = t - q * q
            out.append(q * q + F.add[m0][m])   # slope m0 -> m0 + m
    return tuple(sorted(out))


q = int(sys.argv[1]); F = GF(q)
d = json.load(open(sys.argv[2]))
tot = 0
for i, o in enumerate(d["orbits"]):
    rep = tuple(o["rep"])
    charts = [("id", rep)] + [(f"tau{c}", tau(F, rep, c)) for c in range(q)]
    found = []
    for name, S in charts:
        els = [(c, m, dd) for c in range(q) for m in range(q) for dd in range(q)
               if (c, m, dd) != (0, 0, 0) and apply(F, S, c, m, dd) == S]
        if els:
            found.append((name, els))
    tot += bool(found)
    print(i, o["size"], o["k"], o["colsizes"], o.get("sigma_type", "-"), "unipotent:", found[:2])
print("orbits with a unipotent symmetry fixing R:", tot, "of", len(d["orbits"]))
