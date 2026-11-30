#!/usr/bin/env python3
"""Independent verifier: checks that a point set in PG(2,p), p prime,
meets every line in between 1 and C points.

usage: python3 src/verify.py results/q11_cap4.txt 11 4
Pure standard library, no dependency on the search code.
"""
import itertools, sys

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, p)
            return tuple(y * inv % p for y in v)
    raise ValueError("zero vector is not a projective point")

def main():
    path, p, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    assert len(pts) == p * p + p + 1
    S = []
    for line in open(path):
        line = line.strip()
        if line and not line.startswith("#"):
            S.append(norm(map(int, line.split()), p))
    assert len(set(S)) == len(S), "duplicate points"
    S = set(S)
    # lines are dual points; point P on line L iff L.P = 0 mod p
    counts = [sum(1 for P in S if sum(a * b for a, b in zip(L, P)) % p == 0) for L in pts]
    hist = {k: counts.count(k) for k in sorted(set(counts))}
    ok = min(counts) >= 1 and max(counts) <= C
    print(f"PG(2,{p}) |S|={len(S)} lines={len(counts)} min={min(counts)} max={max(counts)} hist={hist}")
    print("OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
