"""Gain of Ball (on U) + Blokhuis (on D) in the upper half IF special points Q (off S, no tangent) are excluded.
Also reports, per upper-half size, the minimum over types of the excess E_U = |U| - t(p+1) and of f, to
quantify the bound needed.  Usage: python3 noQ_gain.py pmax"""
import sys, math
from sympy import isprime
sys.path.insert(0, '.')
from window_upper import types

pmax = int(sys.argv[1])
tot = 0; totk = 0
for p in range(5, pmax+1):
    if not isprime(p): continue
    hi = math.floor((4*p+5+math.sqrt(16*p+17))/2)
    killed = []; ups = []
    for s in range(2*p+3, hi+1):
        ts = types(p, s)
        if not ts: continue
        ups.append(s)
        T = s-p-1; t = -(-T//3); caseA = (s % 3) == ((1-p) % 3)
        ok = False
        for (t1, t2, t3, t4) in ts:
            f = t2+t3; U = t2+t3+t4
            good = True
            if caseA and 2*f < 3*(p+1): good = False
            if 0 < t < p/2 and 2*U < (2*t+1)*(p+1): good = False
            if good: ok = True; break
        if not ok: killed.append(s)
    tot += len(ups); totk += len(killed)
    if p < 120 or killed: print(p, "upper", (ups[0], ups[-1]), len(ups), "killed if no Q:", killed)
print("total", tot, "killed", totk)
