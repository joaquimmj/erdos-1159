"""Control at q = 27 (characteristic 3): hole-leaving cover number of the stored (1..4)-sets of PG(2,27)
(wave-32 data).  MILP upper bounds only (time limit).  Output out/q27.txt"""
import os, random
from pg import plane, read_json_sets, loads
from kappa import kappa_z, uncovered
PL = plane(27); out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'q27.txt'), 'w')
seen = set()
for k, S in enumerate(read_json_sets(27)):
    if tuple(S) in seen: continue
    seen.add(tuple(S)); ld = loads(PL, S); assert 1 <= min(ld) and max(ld) <= 4
    t = [ld.count(i) for i in range(1, 5)]
    for z in random.Random(k).sample(S, 2):
        L, lb, st = kappa_z(PL, S, z, tl=120.0)
        ZL = uncovered(PL, L)
        line = 'q=27 set#%d s=%d t=%s z=%d kappa_z<=%d (lb %s, %s) 2q-kappa=%d |Z_L|=%d' % (k, len(S), t, z, len(L), lb, st, 54 - len(L), len(ZL))
        print(line, flush=True); out.write(line + '\n'); out.flush()
    if len(seen) >= 3: break
