"""Independent verifier for point sets given in homogeneous coordinates 'a b c' over F_p (p prime):
enumerates all p^2+p+1 lines [u:v:w] and reports the load spectrum."""
import sys, os, glob
from collections import Counter
def normal(v, p):
    for x in v:
        if x % p:
            inv = pow(x, p-2, p); return tuple((y*inv) % p for y in v)
def proj_points(p):
    return [(x, y, 1) for x in range(p) for y in range(p)] + [(1, m, 0) for m in range(p)] + [(0, 1, 0)]
def check(fn):
    pts = []
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        pts.append(tuple(int(t) for t in line.split()[:3]))
    import re
    if os.path.basename(fn).startswith('PG2_'): p = int(os.path.basename(fn).split('_')[1])
    else: p = int(re.search(r'PG\(2,(\d+)\)', open(fn).readline()).group(1))
    S = set(normal(P, p) for P in pts)
    assert len(S) == len(pts), 'duplicate points'
    lds = Counter()
    for (u, v, w) in proj_points(p):
        lds[sum(1 for (a, b, c) in S if (u*a + v*b + w*c) % p == 0)] += 1
    return p, len(S), dict(sorted(lds.items()))
if __name__ == '__main__':
    for fn in sys.argv[1:]:
        p, s, sp = check(fn)
        print('%-26s p=%d |S|=%d (2p%+d) min=%d max=%d %s' % (os.path.basename(fn), p, s, s-2*p, min(sp), max(sp), sp))
