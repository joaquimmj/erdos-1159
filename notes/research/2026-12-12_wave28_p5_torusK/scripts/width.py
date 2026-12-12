#!/usr/bin/env python3
"""Minimal width D(H) of a cyclic diagonal group H = <diag(g^s, g^t, 1)> of order p-1 (memo, section 2):
D = min over units j mod p-1 and integer lifts of max-min of the lifted exponent set {0, j s, j t}
(projective translation and the six coordinate permutations are built in).  Theorem K* applies with degree D.
Also: is H a K_r group (some exponent difference a unit mod p-1)?
Usage: python3 width.py   (prints the table for the census witnesses and the distribution over all r)"""
import math, sys
from collections import Counter

def width_triple(e, n):
    # minimal width of residues e (tuple of 3 residues mod n incl. 0) over integer lifts
    best = n
    for base in e:
        r = sorted(((x - base) % n) for x in e)   # 0 = r0 <= r1 <= r2 < n
        # circular arrangement: width = n - largest gap
        gaps = [r[1] - r[0], r[2] - r[1], n - r[2]]
        best = min(best, n - max(gaps))
    return best

def D(p, s, t):
    n = p - 1
    return min(width_triple((0, j * s % n, j * t % n), n) for j in range(1, n) if math.gcd(j, n) == 1)

def is_kr(p, s, t):
    n = p - 1
    return any(math.gcd(x % n, n) == 1 for x in (s, t, t - s))

if __name__ == '__main__':
    for (p, r) in [(173, 7), (197, 19), (197, 68), (101, 3), (293, 9)]:
        print(f'K_r witness class p={p} r={r}: D = {D(p, 1, r)}')
    for p in (151, 199, 241, 401):
        n = p - 1
        c = Counter(D(p, 1, r) for r in range(2, n))
        print(f'p={p}: distribution of D over all K_r (r=2..p-2): ' + str(sorted(c.items())[:12]) + f' ... max {max(c)}; sqrt(2p)={math.sqrt(2*p):.1f}')
        # genuinely non-K_r cyclic groups (no unit difference), with gcd(s,t,n)=1
        cnt = Counter()
        for s in range(1, n):
            for t in range(s + 1, n):
                if math.gcd(math.gcd(s, t), n) == 1 and not is_kr(p, s, t):
                    cnt[D(p, s, t)] += 1
        print(f'   non-K_r cyclic (s,t) pairs: D distribution {sorted(cnt.items())[:10]}' if cnt else '   no non-K_r cyclic groups of order p-1')
