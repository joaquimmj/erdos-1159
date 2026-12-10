"""LP2 per (q,s): does SOME integer t make LP2 feasible? Try t2 from the middle outward; stop at first feasible.
If none: every t gets an exact Farkas certificate."""
import sys, json, time
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
qs = [int(v) for v in sys.argv[1].split(',')]; out = open(sys.argv[2], 'a')
for q in qs:
    t0 = time.time(); summary = {}
    for s in window(q):
        D = -(s * s - (4 * q + 5) * s + 4 * (q * q + q + 1)) // 2
        cands = [t_from(q, s, t2) for t2 in range(D + 1)]
        cands = [t for t in cands if all(v.denominator == 1 and v >= 0 for v in t)]
        cands.sort(key=lambda t: abs(t[1] - D / 2))
        hit = None; certs = []
        for t in cands:
            if not profiles(q, s - q - 1) or not profiles(q, s - 1):
                certs.append((t, 'noprofile')); continue
            rows, b, cols = build(q, s, tfix=t, pairs=True)
            st, cert = lp_solve(rows, b)
            if st == 'feas': hit = t; break
            certs.append((t, cert))
        if hit is None:
            for t, c in certs:
                out.write(json.dumps({'q': q, 's': s, 't': [int(v) for v in t], 'farkas': c if c == 'noprofile' else [str(v) for v in c]}) + '\n')
        summary[s] = (len(cands), hit)
    fs = [s for s, v in summary.items() if v[1] is not None]
    inf = [s for s, v in summary.items() if v[1] is None]
    print(q, 'window', min(summary), max(summary), 'LP2-feasible s range', (min(fs), max(fs)) if fs else None,
          'contiguous', fs == list(range(min(fs), max(fs) + 1)) if fs else None, 'infeasible s', inf, '%.1fs' % (time.time() - t0), flush=True)
