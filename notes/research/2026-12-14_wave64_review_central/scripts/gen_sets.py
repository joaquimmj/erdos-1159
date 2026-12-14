"""Generate (1..4)-sets of PG(2,q), q = 4,5,7,8,9 by SAT (same generator as the wave-63 conic review)
and add the stored witnesses at 7 and 11.  Output: ../out/sets.json  {q: [sorted point index lists]}.
Point indexing = plane.PG of the wave-63 review.  Usage: python3 -B gen_sets.py [per_size]"""
import sys, json, glob
import numpy as np
W63 = '/home/user/erdos-1159/notes/research/2026-12-14_wave63_review_conic/scripts'
sys.path.insert(0, W63)
from plane import PG
import exact_checks as ec

def read(G, fn):
    return sorted(G.idx[G.normalize(tuple(map(int, l.split())))] for l in open(fn) if l.strip() and l[0] != '#')

per = int(sys.argv[1]) if len(sys.argv) > 1 else 25
out = {}
for q in (4, 5, 7, 8, 9):
    G = PG(q)
    lo = int(np.ceil((4 * q + 5 - np.sqrt(24 * q + 9)) / 2)); hi = int((4 * q + 5 + np.sqrt(24 * q + 9)) / 2)
    sets = ec.gen_sets(G, range(max(lo, q + 1), hi + 1), per)
    if q == 7:
        sets.append(read(G, '/home/user/erdos-1159/results/q7_cap4.txt'))
        for fn in sorted(glob.glob('/home/user/erdos-1159/results/test_sets/q7_cap4_*.txt')):
            try:
                sets.append(read(G, fn))
            except Exception as e:
                print('skip', fn, e)
    out[q] = sorted(set(tuple(sorted(map(int, S))) for S in sets))
    print(q, len(out[q]), flush=True)
G = PG(11)
out[11] = [read(G, '/home/user/erdos-1159/results/q11_cap4.txt')]
json.dump({str(k): [list(S) for S in v] for k, v in out.items()}, open('../out/sets.json', 'w'))
