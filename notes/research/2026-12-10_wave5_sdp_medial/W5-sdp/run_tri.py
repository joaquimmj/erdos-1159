import sys, time
from sdp3 import Model
import direct
p = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 4
t0=time.time()
m = Model(p, cap=cap, triple_anchor=True)
for o in ['min_s', 'max_s']:
    st, v, y = direct.solve(m, o)
    print(p, cap, o, st, v if o=='min_s' else -v, time.time()-t0, flush=True)
