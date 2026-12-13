"""Run the two-point model on all profiles with Vsum < 2 (q given) or Vsum = 0 ('U'); every O'-type."""
import sys, time
from profiles import profiles
from twopoint import model, types
q, sel = int(sys.argv[1]), sys.argv[2]
tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
pr, w = profiles(q)
print('# q=%d window=%s two-point model, CP-SAT 1 worker, %gs per O\'-type; solutions re-checked by verify()' % (q, w, tl))
for d in pr:
    if (sel == 'U' and d['Vsum'] != 0) or (sel == 'V<2' and d['Vsum'] >= 2):
        continue
    for k0, sp in types(q, d['sigma'], d['a']):
        t0 = time.time()
        st, sol = model(q, d['sigma'], d['a'], k0, sp, tl)
        print(d['sigma'], d['a'], 's=%d' % d['s'], 'Vsum=%s' % d['Vsum'], "k0=%d sigma'=%d" % (k0, sp), st,
              '%.1fs' % (time.time() - t0), ('kc=%s' % sol['kc']) if sol else '', flush=True)
