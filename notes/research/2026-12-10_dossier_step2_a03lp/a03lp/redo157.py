import sys, json
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
q = 157; out = open('farkas_pairs.jsonl', 'a')
for s in (345, 346, 347):
    D = -(s*s-(4*q+5)*s+4*(q*q+q+1))//2
    for t2 in range(D+1):
        t = t_from(q, s, t2)
        if not all(v.denominator == 1 and v >= 0 for v in t): continue
        rows, b, cols = build(q, s, tfix=t, pairs=True)
        st, cert = lp_solve(rows, b)
        assert st == 'infeas', (s, t)
        out.write(json.dumps({'q': q, 's': s, 't': [int(v) for v in t], 'farkas': [str(v) for v in cert]}) + '\n'); out.flush()
print('ok')
