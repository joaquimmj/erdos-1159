"""Independent checker: python3 check.py q C mode A model_file  (model = cadical 'v' lines or list of ints)."""
import sys
from plane import Plane
q, C, mode, A, mf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
P = Plane(q)
lits = []
for line in open(mf):
    if line.startswith('c'):
        continue
    if line.startswith('v') or line[:1].lstrip('-').isdigit():
        lits += [int(t) for t in line.split() if t not in ('v',)]
S = {l - 1 for l in lits if 0 < l <= P.N}
V = P.idx[(0, 1, 0)]
loads = [sum(1 for i in on if i in S) for on in P.L]
assert min(loads) >= 1 and max(loads) <= C, (min(loads), max(loads))
tv = sorted(loads[j] for j in P.through[V])
inV = V in S
heavy = sum(1 for j in P.through[V] if loads[j] > A)
assert inV == (mode == 'in') and heavy <= 1, (inV, heavy)
from collections import Counter
print('OK q=%d |S|=%d pencil=%s spectrum=%s' % (q, len(S), dict(Counter(tv)), dict(sorted(Counter(loads).items()))))
