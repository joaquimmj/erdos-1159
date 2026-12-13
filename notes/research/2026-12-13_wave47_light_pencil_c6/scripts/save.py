"""python3 save.py q model_in out_file : keep the point literals of a model (1-based point indices)
and append the point coordinates (x,y,z) as a comment line."""
import sys
from plane import Plane
q, mf, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
P = Plane(q)
lits = []
for l in open(mf):
    if l.startswith('v') or l[:1].lstrip('-').isdigit():
        lits += [int(t) for t in l.split() if t != 'v']
S = sorted(l for l in lits if 0 < l <= P.N)
with open(out, 'w') as f:
    f.write(' '.join(map(str, S)) + '\n')
    f.write('c points ' + ' '.join('%d,%d,%d' % P.pts[i - 1] for i in S) + '\n')
