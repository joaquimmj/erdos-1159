"""For p <= P: every divisor m of N with orbit size h=N/m in [p/4, 4p]: max mu_m (= max line/orbit intersection)."""
import sys
from singer import singer, divisors
from singer_scan import primes
P = int(sys.argv[1]); rows = []
for p in primes(5, P):
    N, D = singer(p)
    for m in divisors(N):
        h = N//m
        if p/4 <= h <= 4*p and 1 < m < N:
            mu = [0]*m
            for d in D: mu[d % m] += 1
            rows.append((p, m, h, round(h/p, 2), max(mu), mu.count(0)/m))
for r in rows: print(*r)
