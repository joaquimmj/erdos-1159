# Curated driver for p = 29..37 (budget): e*(S) vs e0, random control of the same size only where cheap.
import sys, time, random, json
from sets import prime_sets
from flag_interp import Interp, estar_fast
from ff import loads
want = sys.argv[1].split(',')
rnd = sys.argv[2] == '1' if len(sys.argv) > 2 else False
L = [x for x in prime_sets() if x[0] in want]
rng = random.Random(7); cache = {}
for name, q, C, S in L:
    if q not in cache: cache[q] = Interp(q)
    I = cache[q]; t = time.time()
    e, e0, rec = estar_fast(I, S, C)
    out = dict(name=name, q=q, C=C, s=len(S), estar=e, e0=e0,
               detail={k: (v['dimV'], v['sigma']) for k, v in sorted(rec.items())})
    if rnd:
        R = rng.sample(range(len(I.G.P)), len(S)); er, _, _ = estar_fast(I, R, C)
        out.update(estar_random=er, random_maxload=max(loads(I.G, R)))
    out['sec'] = round(time.time() - t, 1)
    print(json.dumps(out), flush=True)
