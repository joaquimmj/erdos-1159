#!/usr/bin/env python3
"""Items for type-(1,2,4) sets of size 2p+3 in PG(2,p), p = 3r+1 prime, normalised at a point P0 with
a4(P0) = kmax (passed), a1(P0) = 2k-p-1 >= 1 tangents, a2(P0) = 2p+2-3k.
Pencil at P0 minus the tangent L0: p slopes; pattern = (M: k slopes with 3 further points, B: a2 slopes with 1,
T: a1-1 slopes with 0).  Enumerate orbits of AGL(1,p) on patterns; output canonical (lexmin) representatives.
Then for each pattern: mu0 = min M, mu1 = second smallest of M; column mu0 = {0,1,t}, t in anharmonic reps,
column mu1 contains 0.
"""
import sys, itertools
def main(p, k, s):
    a1 = p + 2 - s + 2*k; a2 = s - 1 - 3*k
    assert a1 >= 1 and a2 >= 0
    nT = a1 - 1; nB = a2; nM = k
    assert nT + nB + nM == p
    G = [(l, c) for l in range(1, p) for c in range(p)]
    seen = set(); reps = []
    for M in itertools.combinations(range(p), nM):
        rest = [x for x in range(p) if x not in M]
        for B in itertools.combinations(rest, nB):
            T = tuple(x for x in rest if x not in B)
            key = (M, B, T)
            if key in seen: continue
            orb = set()
            for (l, c) in G:
                f = lambda s: tuple(sorted((l*x + c) % p for x in s))
                orb.add((f(M), f(B), f(T)))
            seen |= orb
            reps.append(min(orb))
    return reps

def anh(p):
    inv = lambda x: pow(x, p-2, p)
    seen = set(); reps = []
    for a in range(2, p):
        if a in seen: continue
        o = {a, inv(a), (1-a) % p, inv((1-a) % p), a*inv((a-1) % p) % p, (a-1)*inv(a) % p}
        seen |= o; reps.append(a)
    return reps

if __name__ == '__main__':
    p, k, s = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    reps = main(p, k, s)
    for (M, B, T) in reps:
        for t in anh(p):
            print(' '.join(map(str, M)), ';', ' '.join(map(str, B)), ';', ' '.join(map(str, T)), ';', t)
    sys.stderr.write(f"patterns {len(reps)} items {len(reps)*len(anh(p))}\n")
