"""V in S side: min over essential V of h_4 and of u (lines of load != 3), per prime witness, against a
uniform random control R1 of the same size (min over V in R1 of the same quantities; R1 is not blocking,
so it is a heuristic null only).  usage: python3 inS_stats.py MANIFEST PMAX NREP"""
import sys, json
import numpy as np
from hpl import Plane, read_points, to_indices
from hcount import h_counts

ROOT = '../../../../'
rng = np.random.default_rng(9)
man = json.load(open(sys.argv[1])); PMAX = int(sys.argv[2]); NREP = int(sys.argv[3])
planes = {}
print('p\tC\ts\ts-2p\tmin_h4_ess\tmin_u_ess\tR1_min_h4_inS(med)\tR1_min_u_inS(med)\tpath')
for rec in sorted(man, key=lambda r: (r['p'], r['C'], r['s'])):
    p = rec['p']
    if p > PMAX:
        continue
    PL = planes.setdefault(p, Plane(p)); q = p
    S = to_indices(PL, read_points(ROOT + rec['path'])); s = len(S)
    def mins(T, essential_only):
        ld, cnt = h_counts(PL, T, 4)
        inS = np.zeros(PL.N, bool); inS[T] = True
        sel = inS & ((q + 1 - cnt[2]) >= 1) if essential_only else inS
        u = (q + 1) - (cnt[3] - cnt[4])
        return int(cnt[4][sel].min()), int(u[sel].min())
    a, b = mins(S, True)
    R = [mins(np.sort(rng.choice(PL.N, s, replace=False)), False) for _ in range(NREP)]
    print(f"{p}\t{rec['C']}\t{s}\t{s-2*p}\t{a}\t{b}\t{np.median([r[0] for r in R]):.0f}\t{np.median([r[1] for r in R]):.0f}\t{rec['path'].split('/')[-1]}", flush=True)
