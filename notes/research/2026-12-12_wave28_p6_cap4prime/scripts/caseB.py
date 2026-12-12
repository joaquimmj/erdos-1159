"""Case B (s = 1 mod 3) for primes p = 2 mod 3: sizes allowed by the moments and W1-A05 Thm 1(B)
(f >= (N-s)/(p-1)) versus those also allowed by the Ball-U inequality 2 t2 + t3 >= (5p+7)/2 (s <= 2p+1;
for s >= 2p+2 the inequality is not applied).  Usage: python3 caseB.py pmax"""
import sys
from sympy import isprime
from window import types
pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
for p in range(5, pmax+1):
    if not isprime(p) or p % 3 != 2: continue
    N = p*p+p+1
    old, new = [], []
    for s in range(p, 3*p+5):
        if s % 3 != 1: continue
        ts = types(p, s)
        if not ts: continue
        f = ts[0][1]+ts[0][2]
        if f*(p-1) < N-s: continue
        old.append(s)
        if s > 2*p+1 or any(2*a[1]+a[2] >= (5*p+7)/2 for a in ts):
            new.append(s)
    print(f"p={p}: case-B sizes after Thm 1(B): {len(old)} {old[0] if old else ''}..{old[-1] if old else ''}; "
          f"after Ball-U: {len(new)} {new[0] if new else ''}..{new[-1] if new else ''}; removed {sorted(set(old)-set(new))}")
