# usage: checkmodel.py q shape C solver_output  -> verifies a SAT witness independently of the encoding
import sys
from plane import Plane
q, shape, C = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); P = Plane(q)
lits = [int(t) for ln in open(sys.argv[4]) if ln.startswith('v') for t in ln.split()[1:]]
S = [l - 1 for l in lits if 0 < l <= P.N]
ld = P.loads(S); assert min(ld) >= 1 and max(ld) <= C, (min(ld), max(ld))
thru = [ld[c] for c in range(q)] + [ld[-1]]
print(f"q={q} shape={shape} |S|={len(S)} loads in [{min(ld)},{max(ld)}] R in S={P.R in S} loads through R={sorted(thru)}"
      f" tangent-free(R)={min(thru) >= 2 and P.R not in S}")
print("S =", sorted(S))
