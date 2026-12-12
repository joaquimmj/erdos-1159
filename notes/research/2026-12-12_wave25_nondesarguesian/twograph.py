#!/usr/bin/env python3
"""Two-graph ansatz in a translation plane of odd order q = p^r (affine points (x, y) in GF(q)^2):
    S = {(x, l(x)) : x} u {(x, -l(x)) : x} u {one ideal point},
l(x) = sum_i a_i x^(p^i) additive.  In PG(2,3^r) with l(x) = x^3 this is (our reading of) the Bruen–Fisher
set; in characteristic p the two graphs give loads <= 2p, so only p = 3 is of interest for cap 4.
The script samples random additive l (or all of them if q^r is small), adds the ideal point through which
all lines missed by the two graphs pass (if they are concurrent), and records the largest line load.

usage: python3 twograph.py NAME SAMPLES SEED [CAP [a0,a1,.. ...]]   -> prints the histogram of max loads and one witness
"""
import random, sys
import numpy as np
import planes


def main():
    name, samples, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    cap = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    fixed = [list(map(int, c.split(","))) for c in sys.argv[5:]]   # optional explicit coefficient lists
    rng = random.Random(seed)
    if name.startswith("DHALL"):
        raise SystemExit("translation planes only")
    F, comps = planes.spread_of(name)
    Q = F.q
    lines = planes.plane_from_spread(F, comps)
    N = len(lines)
    La = np.array(lines, dtype=np.int64)
    frob = [[F.pw(x, F.p ** i) for x in range(Q)] for i in range(F.h)]
    hist = {}
    witness = None
    total = Q ** F.h
    exhaustive = total <= samples
    it = range(len(fixed)) if fixed else (range(total) if exhaustive else range(samples))
    for t in it:
        if fixed:
            a = fixed[t]
        elif exhaustive:
            a = [(t // Q ** i) % Q for i in range(F.h)]
        else:
            a = [rng.randrange(Q) for _ in range(F.h)]
        if not any(a):
            continue
        l = [0] * Q
        for x in range(Q):
            s = 0
            for i in range(F.h):
                if a[i]:
                    s = int(F.add[s, F.mul[a[i], frob[i][x]]])
            l[x] = s
        mask = np.zeros(N, dtype=np.int64)
        for x in range(Q):
            mask[x * Q + l[x]] = 1
            mask[x * Q + int(F.neg[l[x]])] = 1
        loads = mask[La].sum(axis=1)
        zero = np.nonzero(loads == 0)[0]
        if len(zero):
            common = set(lines[zero[0]])
            for z in zero[1:]:
                common &= set(lines[z])
            if not common:
                hist["not concurrent"] = hist.get("not concurrent", 0) + 1
                continue
            P = min(common)
            mask[P] = 1
            loads = mask[La].sum(axis=1)
        mx = int(loads.max())
        hist[mx] = hist.get(mx, 0) + 1
        if mx <= cap and witness is None:
            witness = (a, sorted(np.nonzero(mask)[0].tolist()))
    print("# %s q=%d %s samples: max-load histogram %s" % (name, Q, "exhaustive" if exhaustive else "random",
                                                          sorted(hist.items(), key=str)))
    if witness:
        print("FOUND %s C=%d |S|=%d l-coefficients(a_0..a_%d)=%s" % (name, cap, len(witness[1]), F.h - 1, witness[0]))
        print(" ".join(map(str, witness[1])))
    else:
        print("NOTFOUND")


if __name__ == "__main__":
    main()
