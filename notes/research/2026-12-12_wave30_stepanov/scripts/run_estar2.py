# Driver (binary-search version): e*(S) vs e0 for witness sets with p in [pmin,pmax], q27, and controls.
import sys, time, random, json
from sets import prime_sets, q27_sets
from flag_interp import Interp, estar_fast
from ff import loads
which = sys.argv[1]
if which == 'q27': L = q27_sets()
else:
    pmin, pmax = int(sys.argv[2]), int(sys.argv[3]); L = [x for x in prime_sets() if pmin <= x[1] <= pmax]
rng = random.Random(7)
cache = {}
for name, q, C, S in L:
    if q not in cache: cache[q] = Interp(q)
    I = cache[q]; t = time.time()
    e, e0, rec = estar_fast(I, S, C)
    R = rng.sample(range(len(I.G.P)), len(S))
    er, _, _ = estar_fast(I, R, C)
    out = dict(name=name, q=q, C=C, s=len(S), estar=e, e0=e0, estar_random=er, random_maxload=max(loads(I.G, R)),
               detail={k: (v['dimV'], v['sigma']) for k, v in sorted(rec.items())}, sec=round(time.time() - t, 1))
    print(json.dumps(out), flush=True)
