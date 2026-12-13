"""Match q = 9 sets against the 7 W45 B0 G-orbits (G = flag stabiliser of (R, l_inf) incl. Frobenius,
|G| = 93312), and against the Stab(R)-classes via tau_c : (X:Y:Z) -> (Z:Y:X - cZ).
Point encoding as in W45: affine (x,y) -> 9x + y, slope (m) -> 81 + m.  F_9 = F_3[i]/(i^2+1), a0 + 3 a1.
usage: orbits_q9.py sets.jsonl   (each line: {"pts": [...]} in this encoding)
"""
import json, sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF

F = GF(3, 2); q = 9
A, M, inv, fr = F.add, F.mul, F.inv, F.frob


def group_maps():
    rows = []
    for phi in (np.arange(q), fr):
        for a in range(1, q):
            for c in range(q):
                for b in range(1, q):
                    for m in range(q):
                        for d in range(q):
                            r = np.zeros(q * q + q, dtype=np.int16)
                            xs = np.repeat(np.arange(q), q); ys = np.tile(np.arange(q), q)
                            xp, yp = phi[xs], phi[ys]
                            X = A[M[a, xp], c]
                            Y = A[A[M[b, yp], M[m, xp]], d]
                            r[:q * q] = X * q + Y
                            ms = np.arange(q)
                            r[q * q:] = q * q + M[A[M[b, phi[ms]], m], inv[a]]
                            rows.append(r)
    return np.array(rows)


P = group_maps()
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "w45_q9_B0_orbits.json")))
orbit_sets = []
for o in W["orbits"]:
    arr = np.sort(P[:, o["rep"]], axis=1)
    orbit_sets.append({tuple(r) for r in arr.tolist()})


def tau(pts, c):
    """(X:Y:Z) -> (Z:Y:X - cZ) on the encoding; R = (0:1:0) fixed; returns None if R would enter."""
    out = []
    for t in pts:
        if t < q * q:
            x, y = divmod(t, q); X, Y, Z = x, y, 1
        else:
            X, Y, Z = 1, t - q * q, 0
        X2, Y2, Z2 = Z, Y, A[X, F.neg[M[c, Z]]]
        if Z2 != 0:
            iz = inv[Z2]; out.append(int(M[X2, iz]) * q + int(M[Y2, iz]))
        elif X2 != 0:
            out.append(q * q + int(M[Y2, inv[X2]]))
        else:
            return None
    return tuple(sorted(out))


def which(pts):
    key = tuple(sorted(pts))
    g = [i for i, s in enumerate(orbit_sets) if key in s]
    cls = set(g)
    for c in range(q):
        t = tau(key, c)
        if t is not None:
            cls |= {i for i, s in enumerate(orbit_sets) if t in s}
    return g, sorted(cls)


if __name__ == "__main__":
    from collections import Counter
    cg, cc = Counter(), Counter()
    for line in open(sys.argv[1]):
        d = json.loads(line)
        g, cl = which(d["pts"])
        cg[tuple(g)] += 1; cc[tuple(cl)] += 1
    print("G-orbit hits (W45 orbit indices):", dict(cg))
    print("orbits reachable via tau_c (Stab(R)-class):", dict(cc))
