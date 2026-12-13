"""Decode a CaDiCaL model into a point set, verify it independently, print profile.
usage: decode.py q solver_log out_set_file"""
import sys
from plane import Plane

q, log, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
P = Plane(q)
true = set()
for line in open(log):
    if line.startswith('v '):
        for t in line.split()[1:]:
            v = int(t)
            if 0 < v <= P.N:
                true.add(v - 1)
S = sorted(true)
loads = [sum(1 for i in on if i in true) for on in P.L]
O = P.point((0, 1, 0))
pen = sorted(loads[j] for j in P.through[O])
from collections import Counter
with open(out, 'w') as f:
    f.write('# PG(2,%d) point set, homogeneous coordinates (field elements as integers)\n' % q)
    for i in S:
        f.write('%d %d %d\n' % P.pts[i])
print('|S|=%d loads=%d..%d O_in=%d pencil=%s t=%s' % (
    len(S), min(loads), max(loads), int(O in true), dict(Counter(pen)), dict(sorted(Counter(loads).items()))))
