# usage: dprofile.py q solver_output : per-slope load histograms of a witness (checks the bookkeeping identities)
import sys
from collections import Counter
from plane import Plane
q = int(sys.argv[1]); P = Plane(q)
S = set(int(t) - 1 for ln in open(sys.argv[2]) if ln.startswith('v') for t in ln.split()[1:] if 0 < int(t) <= P.N)
tot = 0; Ds = []
for m in range(q):
    ld = [sum(1 for i in P.lines[(m, b)] if i in S) for b in range(q)]
    h = Counter(ld); D = h[2] + h[3]; Ds.append(D); tot += sum((4 - x) * (x - 1) for x in ld)
    print(f"m={m} (m) in S={q*q+m in S} hist={dict(sorted(h.items()))} D={D}")
print("sum over nonvertical lines of (4-x)(x-1) =", tot, " 4q =", 4 * q, " D(m) =", Ds, " sum =", sum(Ds))
print("affine part:", sorted(divmod(i, q) for i in S if i < q * q), " at infinity:", sorted(i - q*q for i in S if i >= q*q))
