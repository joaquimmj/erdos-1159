"""How often is the Singer class non-empty in the window?  For primes p <= X:
W(C, d0) = { d | N : d0 <= d <= (C-1)(p+1), N/d >= d0 }   (N = p^2+p+1).
Below d0 the subgroup order is bounded; above (C-1)(p+1) Theorem A excludes cap C.
Also counts primes with N prime or 3*prime (no Singer subgroup of order and index both > 3).
Usage: python3 window_stats.py X
"""
import sys
from sympy import factorint, primerange, divisors

X = int(sys.argv[1])
bands = [(10**k, 10**(k+1)) for k in range(1, 7) if 10**k < X]
Cs = [6, 8, 12]; d0s = [10, 100]
print("band  #primes  N=prime|3prime  " + "  ".join(f"empty(C={C},d0={d0})" for C in Cs for d0 in d0s)
      + "  empty(C=8,d0=sqrt p)")
for lo, hi in bands:
    hi = min(hi, X + 1)
    n = 0; np3 = 0; emp = {(C, d0): 0 for C in Cs for d0 in d0s}; emps = 0
    for p in primerange(max(lo, 5), hi):
        n += 1
        N = p * p + p + 1
        f = factorint(N)
        core = {k: v for k, v in f.items() if k != 3}
        if sum(core.values()) == 1: np3 += 1
        ds = divisors(N)
        for C in Cs:
            for d0 in d0s:
                if not any(d0 <= d <= (C - 1) * (p + 1) and N // d >= d0 for d in ds):
                    emp[(C, d0)] += 1
        s = int(p ** 0.5)
        if not any(s <= d <= 7 * (p + 1) and N // d >= s for d in ds): emps += 1
    print(f"{lo}-{hi-1}  {n}  {np3/n:.3f}  " + "  ".join(f"{emp[(C,d0)]/n:.3f}" for C in Cs for d0 in d0s)
          + f"  {emps/n:.3f}", flush=True)
