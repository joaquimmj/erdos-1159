"""Independent exact re-verification of every stored Farkas certificate.
For each record: rebuild the constraint system from scratch (lp.build), check y^T A_j >= 0 for EVERY column j
(all variables are >= 0) and y^T b < 0, in exact integer/rational arithmetic. Also re-derives t for LP2 records."""
import sys, json
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
n = bad = nop = 0
for line in open(sys.argv[1]):
    d = json.loads(line); q, s = d['q'], d['s']
    if d['farkas'] == 'noprofile':
        assert not profiles(q, s - q - 1) or not profiles(q, s - 1); nop += 1; continue
    y = [F(v) for v in d['farkas']]
    if 't' in d:
        t = tuple(F(v) for v in d['t'])
        assert t == t_from(q, s, int(t[1])) and all(v >= 0 for v in t)
        rows, b, cols = build(q, s, tfix=t, pairs=True)
    else:
        rows, b, cols = build(q, s)
    ok = check_farkas_exact(rows, b, y); n += 1; bad += (not ok)
    if not ok: print('FAILED', q, s, d.get('t'))
print(sys.argv[1], 'verified', n, 'failed', bad, 'no-profile records', nop)
