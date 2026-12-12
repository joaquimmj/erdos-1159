#!/usr/bin/env python3
"""Check the identity C_3(h2,h3) = (h2,h3)_m, the cyclotomic number of order m of F_{p^3}:
   (i,j)_m = #{x in F_{p^3} : log x = i mod m, log(1-x) = j mod m},  m | p^2+p+1 (so F_p^* lies in the index-m
   subgroup), for all nonzero distinct i, j.  Uses the Singer tables of singer_corr.py.
Usage: python3 cyclo_check.py p m"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singer_corr import find_field, mul, normalize, profile

def full_logs(p):
    a, b = find_field(p); Q = p ** 3 - 1
    for g in [(c0, 1, 0) for c0 in range(p)] + [(c0, c1, 1) for c0 in range(p) for c1 in range(p)]:
        logs = {}; cur = (1, 0, 0); ok = True
        for i in range(Q):
            if cur in logs: ok = False; break
            logs[cur] = i; cur = mul(cur, g, a, b, p)
        if ok and len(logs) == Q: return logs

p, m = int(sys.argv[1]), int(sys.argv[2])
logs = full_logs(p)
# projective logs mod N from the same generator: log of normalized point = log(v) - log(scalar); mod m it is log(v) mod m
plog = {}
for v, i in logs.items(): plog.setdefault(normalize(v, p), i % m)
L = profile(p, plog, m)
cyc = np.zeros((m, m), dtype=np.int64)
for v, i in logs.items():
    w = ((1 - v[0]) % p, (-v[1]) % p, (-v[2]) % p)
    if w in logs: cyc[i % m, logs[w] % m] += 1
bad = 0; tot = 0
for h2 in range(1, m):
    for h3 in range(1, m):
        if h2 == h3: continue
        c3 = int(np.sum(L * np.roll(L, -h2) * np.roll(L, -h3)))
        tot += 1; bad += (c3 != cyc[h2, h3])
print(f'p={p} m={m}: patterns={tot} mismatches={bad}; cyclotomic mean={cyc[1:,1:].mean():.2f}, p^3/m^2={p**3/m**2:.2f}')
