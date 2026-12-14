# CP-SAT on the full (non-symmetric) model, q given, size window [lo,hi]; 1 worker.
import sys, json, numpy as np
from pg3 import PG
from symsat import solve
q, C, lo, hi, tl, outf = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
G = PG(q); orbs = [[i] for i in range(G.N)]
st, ch = solve(G, C, orbs, orbs, lo, hi, tl)
print(q, C, lo, hi, st, len(ch) if ch else '')
if ch:
    try: res = json.load(open(outf))
    except Exception: res = []
    res.append(dict(q=q, C=C, M=None, e=0, order=1, lo=lo, hi=hi, status=st, S=sorted(ch), s=len(ch))); json.dump(res, open(outf, 'w'))
