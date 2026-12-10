"""LP2: t fixed to each integer nonneg solution of the identities; add pair-of-lines rows. Exact certs."""
import sys, json, time
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
qs = [int(v) for v in sys.argv[1].split(',')]; out = open(sys.argv[2], 'a')
for q in qs:
    t0 = time.time(); summary = {}
    for s in window(q):
        D = -(s * s - (4 * q + 5) * s + 4 * (q * q + q + 1)) // 2
        feas_t = []; ninf = 0; nt = 0
        for t2 in range(0, D + 1):
            t = t_from(q, s, t2)
            if any(v.denominator != 1 or v < 0 for v in t): continue
            nt += 1
            if not profiles(q, s - q - 1) or not profiles(q, s - 1):
                ninf += 1; continue
            rows, b, cols = build(q, s, tfix=t, pairs=True)
            st, cert = lp_solve(rows, b)
            if st == 'feas': feas_t.append(tuple(int(v) for v in t))
            else:
                ninf += 1
                out.write(json.dumps({'q': q, 's': s, 't': [int(v) for v in t], 'farkas': [str(v) for v in cert]}) + '\n')
        summary[s] = (nt, len(feas_t), feas_t)
    fs = [s for s, v in summary.items() if v[1] > 0]
    print(q, 'window', min(summary), max(summary), 'feasible s:', fs, '%.1fs' % (time.time() - t0), flush=True)
    for s, (nt, nf, ft) in summary.items():
        print('   s=%d integer-t candidates=%d feasible=%d' % (s, nt, nf), ('t2 range %d..%d' % (min(x[1] for x in ft), max(x[1] for x in ft))) if ft else '', flush=True)
