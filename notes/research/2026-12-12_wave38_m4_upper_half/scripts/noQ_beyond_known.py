"""How many upper-half sizes Ball (on U) + Blokhuis (on D) branch (i) alone removes beyond the known baseline
(W1-A05 Thm 1 + Thm 2, imported from baseline_vs_new.known_ok). After review R3/R5 these removals are no longer
conditional: Lemma Q at full strength closes branch (ii) for them (see baseline_vs_new.py).
Usage: python3 noQ_beyond_known.py pmax"""
import sys, math
from sympy import isprime
from window_upper import types
from baseline_vs_new import known_ok
pmax = int(sys.argv[1]); tot = gain = 0; ex = []
for p in range(7, pmax+1):
    if not isprime(p): continue
    hi = math.floor((4*p+5+math.sqrt(16*p+17))/2)
    for s in range(2*p+3, hi+1):
        ts = types(p, s)
        if not ts: continue
        tot += 1
        if not any(known_ok(p, s, ty[1]+ty[2]) for ty in ts): continue
        T = s-p-1; t = -(-T//3); A = (s % 3) == ((1-p) % 3)
        if not any(known_ok(p, s, f) and not (A and 2*f < 3*(p+1)) and not (0 < t < p/2 and 2*(t2+t3+t4) < (2*t+1)*(p+1))
                   for (t1, t2, t3, t4) in ts for f in [t2+t3]):
            gain += 1; ex.append((p, s))
print("upper-half sizes", tot, "extra removals by branch (i) beyond W1-A05 Thm 1+2", gain); print(ex[:40])
