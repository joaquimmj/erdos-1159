"""Independent check of SA witnesses: python3 verify_modr.py file p mode param  (mode B: no load = 0 mod param; C: loads in [1,param])."""
import sys, itertools
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import norm
f, p, mode, par = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
S = {norm(map(int, l.split()), p) for l in open(f) if l.strip() and not l.startswith('#')}
loads = [sum(1 for P in S if sum(a*b for a, b in zip(L, P)) % p == 0) for L in pts]
ok = all(x % par for x in loads) if mode == 'B' else all(1 <= x <= par for x in loads)
hist = {k: loads.count(k) for k in sorted(set(loads))}
print(f"{f.split('/')[-1]}: PG(2,{p}) |S|={len(S)} hist={hist} -> {'OK' if ok else 'FAIL'}")
