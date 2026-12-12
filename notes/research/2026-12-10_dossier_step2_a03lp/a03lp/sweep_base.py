import sys, json, time
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
qlist = [int(v) for v in sys.argv[1].split(',')]; out = open(sys.argv[2], 'a')
for q in qlist:
    t0 = time.time(); res = {}
    for s in window(q):
        rows, b, cols = build(q, s)
        if not profiles(q, s - q - 1) or not profiles(q, s - 1):
            res[s] = 'infeas(no profile)'; continue
        st, cert = lp_solve(rows, b)
        res[s] = st
        if st == 'infeas':
            out.write(json.dumps({'q': q, 's': s, 'farkas': [str(v) for v in cert]}) + '\n')
    feas = [s for s, v in res.items() if v == 'feas']
    print(q, 'window', min(res), max(res), 'feasible s:', (min(feas), max(feas)) if feas else None,
          'n_infeas', sum(v != 'feas' for v in res.values()),
          'infeas s:', [s for s, v in res.items() if v != 'feas'], '%.1fs' % (time.time() - t0), flush=True)
