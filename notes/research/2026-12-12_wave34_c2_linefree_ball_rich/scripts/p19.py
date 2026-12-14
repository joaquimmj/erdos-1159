"""p = 19 centre attempt for R0: CP-SAT blocking set of size s with loads <= cap (longer budget), then U.
Usage: python3 p19.py p s cap secsF secsU"""
import sys
from common import PG
from relaxF import sat_blocking, solveU, loads
p, s, cap, a, b = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
G = PG(p); F = sat_blocking(G, s, cap, a)
if F is None: print(f"p={p} s={s} cap={cap}: no F in {a}s"); sys.exit()
x = loads(G, F); st, U, (t, r, Umin, Umax) = solveU(G, F, s, b)
print(f"p={p} s={s} a={s-2*p:+d} F cap{cap} hist={[x.count(k) for k in range(max(x)+1)]} t={t} r={r} |U|in[{Umin},{Umax}] -> {st}"
      + (f" |U|={len(U)} E={len(U)-t*(p+1)}" if U else ''))
