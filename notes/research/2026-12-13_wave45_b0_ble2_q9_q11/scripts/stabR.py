"""Merge G-orbits of flagged pairs (S, ell_inf) into Stab(R)-classes of sets S (R = (0:1:0)).
usage: stabR.py q orbits.json
For every orbit representative and every column c, apply tau_c : (X:Y:Z) -> (Z : Y : X - cZ), which fixes R and
sends the column x = c to ell_inf, and look up the G-orbit of the image (if it is again a model of the same shape).
Also lists the pure translations (x, y) -> (x + c, y + m x + d) in Stab_G of each representative."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from gf import GF
from classify import group, point_maps


def tau(F, pts, c):
    q = F.q
    out = []
    for t in pts:
        if t < q * q:
            x, y = divmod(t, q)
            if x == c:
                out.append(q * q + y)          # (1 : y : 0) = slope point (y)
            else:
                u = F.inv[F.sub[x][c]]
                out.append(F.mul[1][u] * q + F.mul[y][u])
        else:
            out.append(0 * q + (t - q * q))    # (1 : m : 0) -> (0 : m : 1) = affine (0, m)
    return tuple(sorted(out))


def main():
    q = int(sys.argv[1])
    F = GF(q)
    d = json.load(open(sys.argv[2]))
    phis, els = group(F)
    P = point_maps(F, phis, els)
    orbit_sets = []
    for o in d["orbits"]:
        arr = np.sort(P[:, o["rep"]], axis=1)
        orbit_sets.append({tuple(r) for r in arr.tolist()})
    for i, o in enumerate(d["orbits"]):
        rep = tuple(o["rep"])
        hits = []
        for c in range(q):
            img = tau(F, rep, c)
            j = [k for k, s in enumerate(orbit_sets) if img in s]
            hits.append(j[0] if j else None)
        trans = []
        for gi, (pi, a, cc, b, m, dd) in enumerate(els):
            if pi == 0 and a == 1 and b == 1 and (cc, m, dd) != (0, 0, 0):
                if tuple(sorted(P[gi, list(rep)].tolist())) == rep:
                    trans.append((cc, m, dd))
        print(f"orbit {i}: |S|={o['size']} k={o['k']} sigma={o.get('sigma_type')} -> tau_c images in orbits {hits};"
              f" pure translations/shears in Stab: {trans}")


if __name__ == "__main__":
    main()
