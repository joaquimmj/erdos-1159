"""Split witnesses along the Hesse pencil x^3+y^3+z^3 = t xyz (member t, or xyz = 0 as 'inf'):
how many points of S lie on each member, and is the member fully contained in S. -> out/hesse_split.txt"""
import os, numpy as np
from collections import Counter
from common import *
from run_main import witnesses
out = open(os.path.join(HERE, '..', 'out', 'hesse_split.txt'), 'w')
for p, pa, src in witnesses():
    F = GF(p); S = read_set(F, pa); P = all_points(F)
    def par(X):
        c = (X[:, 0]**3 + X[:, 1]**3 + X[:, 2]**3) % p; m = X[:, 0] * X[:, 1] % p * X[:, 2] % p
        return np.where(m == 0, np.where(c == 0, -2, -1), c * np.array([pow(int(v), p - 2, p) if v else 0 for v in m]) % p)
    cs, cp = Counter(par(S).tolist()), Counter(par(P).tolist())
    full = sorted([(cs[t], t) for t in cs if t >= 0 and cs[t] == cp[t] and cs[t] >= 9], reverse=True)
    top = sorted(((cs[t], t) for t in cs if t >= 0), reverse=True)[:4]
    line = '%-24s p=%3d s=%3d  top members (count,t)=%s  full members=%s  on xyz=0: %d' % (
        os.path.basename(pa), p, len(S), top, full, cs[-1] + cs[-2])
    print(line); out.write(line + '\n')
