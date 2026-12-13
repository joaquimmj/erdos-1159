"""Independent check (full incidence matrix, Python) of graph-union sets:
S = union of graphs y = a x^k + b x + c, plus the optimal l_inf part (slope point iff needed; one point if none needed).
Usage: python3 check_union.py q k:a:b:c [k:a:b:c ...]"""
import sys
from collections import Counter
import numpy as np
from plane import Plane
q = int(sys.argv[1]); P = Plane(q); add, mul = P.add, P.mul
S = set()
for spec in sys.argv[2:]:
    k, a, b, c = map(int, spec.split(":"))
    S |= {P.aff(x, add[add[mul[a, P.power(x, k)], mul[b, x]], c]) for x in range(q)}
ld = P.loads(S)
I = [pi for pi in range(q * q, P.N - 1)
     if any(ld[L] == 0 for L in np.nonzero(P.M[:, pi])[0] if L != P.idx[(0, 0, 1)])]
if I:
    S |= set(I)
else:
    S.add(min(range(q * q, P.N), key=lambda pi: P.loads(S | {pi}).max()))
ld = P.loads(S)
print(f"q={q} graphs={sys.argv[2:]} |S|={len(S)} |I|={len(I)} min load={ld.min()} cap={ld.max()} hist={sorted((int(a), int(b)) for a, b in Counter(ld).items())}")
