"""Refined upper-half cut (Lemma Q of the memo): in residue cases A (s = 1-p) and B (s = 1 mod 3) a point Q off S
with no tangent has no 4-line when f < 2p-3-(a-2)/2, hence g2(Q) = p+3-a, g3(Q) = a-2 and f >= p+1.
Combined with Ball on U / Blokhuis on D in the branch without such Q.  Usage: python3 refined_cut.py pmax"""
import sys, math
from sympy import isprime
from window_upper import types

pmax = int(sys.argv[1])
tot = totk = 0
for p in range(5, pmax+1):
    if not isprime(p): continue
    hi = math.floor((4*p+5+math.sqrt(16*p+17))/2)
    ups = []; killed = []
    for s in range(2*p+3, hi+1):
        ts = types(p, s)
        if not ts: continue
        ups.append(s)
        a = s-2*p; T = s-p-1; t = -(-T//3)
        caseA = (s % 3) == ((1-p) % 3); caseB = (s % 3) == 1
        alive = False
        for (t1, t2, t3, t4) in ts:
            f = t2+t3; U = t2+t3+t4
            noQ = not (caseA and 2*f < 3*(p+1)) and not (0 < t < p/2 and 2*U < (2*t+1)*(p+1))
            Qb = t2 >= p+3-a and U >= (t+1)*p-t+2
            if Qb and (caseA or caseB) and 2*f < 4*p-6-(a-2):
                Qb = (t3 >= a-2) and (f >= p+1)
            if noQ or Qb: alive = True; break
        if not alive: killed.append(s)
    tot += len(ups); totk += len(killed)
    if killed or p < 60: print(p, "upper", (ups[0], ups[-1]), len(ups), "killed:", killed)
print("total upper sizes", tot, "killed", totk)
