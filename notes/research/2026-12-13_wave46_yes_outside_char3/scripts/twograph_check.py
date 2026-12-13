"""Rebuild two-graph sets S = graph(x^k) U graph(a x^l + b x + c) U I independently
(full incidence matrix) and print cap, size, load histogram and a point-profile invariant."""
import sys
from collections import Counter
import numpy as np
from plane import Plane

def build(P, k, l, a, b, c):
    q = P.q; add, mul = P.add, P.mul
    S = set()
    for x in range(q):
        S.add(P.aff(x, P.power(x, k)))
        S.add(P.aff(x, add[add[mul[a, P.power(x, l)], mul[b, x]], c]))
    ld = P.loads(S)
    # slope points needed
    I = []
    for m in range(q):
        need = False
        for beta in range(q):
            # line y = m x + beta  <-> [m : -1 : beta]... find via points
            pass
    # simpler: greedy exact rule via incidence: slope point (1:m:0) needed iff some line through it has load 0
    for m in range(q):
        pi = P.idx[(1, m, 0)]
        ls = np.nonzero(P.M[:, pi])[0]
        if any(ld[L] == 0 for L in ls if P.pts[L] != (0, 0, 1)):
            I.append(pi)
    S2 = set(S) | set(I)
    if not I:
        best = None
        for pi in range(q * q, P.N):
            T = set(S) | {pi}
            cp = P.loads(T).max()
            if best is None or cp < best[0]:
                best = (cp, pi)
        S2 = set(S) | {best[1]}
    ld = P.loads(S2)
    return S2, ld

if __name__ == "__main__":
    q = int(sys.argv[1]); P = Plane(q)
    for spec in sys.argv[2:]:
        k, l, a, b, c = map(int, spec.split(","))
        S, ld = build(P, k, l, a, b, c)
        print(f"q={q} k={k} l={l} a={a} b={b} c={c} size={len(S)} min={ld.min()} cap={ld.max()} hist={sorted(Counter(ld).items())}")
        prof = P.point_profile(S)
        print("   point-profile classes:", len(prof), sorted(prof.values()))
