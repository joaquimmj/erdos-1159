# Driver: e*(S) versus the generic threshold e0(|S|,C) for witness sets and random controls.
import sys, time, random, json
from sets import prime_sets, q9_sets, q27_sets
from flag_interp import Interp, generic_e0
from ff import PG
which = sys.argv[1]
rng = random.Random(20261212)
if which == 'q9': L = q9_sets()
elif which == 'q27': L = q27_sets()
else:
    pmax = int(sys.argv[2]); L = [x for x in prime_sets() if x[1] <= pmax]
res = []
cache = {}
for name, q, C, S in L:
    if q not in cache: cache[q] = Interp(q)
    I = cache[q]; t = time.time()
    e, e0, out = I.estar(S, C)
    # random control of the same size
    R = rng.sample(range(len(I.G.P)), len(S))
    er, _, _ = I.estar(R, C)
    from ff import loads
    rmax = max(loads(I.G, R))
    sig = [o['sigma'] for o in out]
    rec = dict(name=name, q=q, C=C, s=len(S), estar=e, e0=e0, estar_random=er, random_maxload=rmax, sigma_by_e=sig, sec=round(time.time()-t, 1))
    print(json.dumps(rec), flush=True); res.append(rec)
