#!/usr/bin/env python3
"""Independent verifier #2 (pair counting, no line enumeration), pure stdlib.
Input: file of homogeneous coordinates 'x y z' (lines starting with # ignored), prime p, cap C.
Method: for every pair of points of S compute the joining line by the cross product (normalised);
a line with load k>=2 is hit by exactly k(k-1)/2 pairs. Incidence double count: sum_l load(l) = |S|(p+1),
so n_1 = |S|(p+1) - sum_{k>=2} k n_k and n_0 = N - n_1 - sum_{k>=2} n_k. Blocking with cap C iff n_0 = 0 and max k <= C.
Also checks p prime, points distinct and nonzero."""
import sys
from collections import Counter
from math import isqrt

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
    raise ValueError('zero vector')

def main():
    path, p, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    assert p > 1 and all(p % r for r in range(2, isqrt(p) + 1)), 'p not prime'
    S = [norm(list(map(int, l.split())), p) for l in open(path) if l.strip() and not l.startswith('#')]
    assert len(set(S)) == len(S), 'duplicate points'
    pairs = Counter()
    for i in range(len(S)):
        a = S[i]
        for j in range(i + 1, len(S)):
            b = S[j]
            L = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
            pairs[norm(L, p)] += 1
    hist = Counter()
    for L, m in pairs.items():
        k = (1 + isqrt(1 + 8 * m)) // 2
        assert k * (k - 1) // 2 == m, 'pair count not triangular'
        hist[k] += 1
    N = p * p + p + 1
    n1 = len(S) * (p + 1) - sum(k * n for k, n in hist.items())
    n0 = N - n1 - sum(hist.values())
    hist[1] = n1; hist[0] = n0
    ok = n0 == 0 and n1 >= 0 and max(hist) <= C
    print(f"PG(2,{p}) |S|={len(S)} hist={dict(sorted((k, v) for k, v in hist.items() if v))} cap<={C}:", 'OK' if ok else 'FAIL')
    sys.exit(0 if ok else 1)

main()
