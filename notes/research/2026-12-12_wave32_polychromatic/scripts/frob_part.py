# Frobenius-invariant colourings of PG(2,q), q = p^h: k colour classes, each a blocking
# set (cap C, or no cap if C = 0), each class a union of orbits of x -> x^p.
# partition = 1: every point coloured; 0: points may stay uncoloured.
# usage: nice -n 19 python3 frob_part.py q k C partition [time_limit]
import sys, json
from pg import PG
from ortools.sat.python import cp_model

q, k, C, part = map(int, sys.argv[1:5]); TL = float(sys.argv[5]) if len(sys.argv) > 5 else 120
G = PG(q); F = G.F; N = G.N; p = F.p


def frob(x):
    r = 1
    for _ in range(p):
        r = int(F.mul[r, x])
    return r


perm = [G.idx[G.normalize(tuple(frob(int(c)) for c in v))] for v in G.P]
cls = [-1] * N; nor = 0
for i in range(N):
    if cls[i] < 0:
        j = i
        while cls[j] < 0:
            cls[j] = nor; j = perm[j]
        nor += 1
m = cp_model.CpModel()
y = [[m.NewBoolVar('') for j in range(k)] for o in range(nor)]
for o in range(nor):
    (m.AddExactlyOne if part else m.AddAtMostOne)(y[o])
seen = set()
for l in G.Lpts:
    key = tuple(sorted(cls[P] for P in l))
    if key in seen:
        continue
    seen.add(key)
    for j in range(k):
        e = sum(y[cls[P]][j] for P in l)
        m.Add(e >= 1)
        if C:
            m.Add(e <= C)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = TL; s.parameters.num_workers = 1
r = s.Solve(m)
print('q=%d k=%d C=%s partition=%d orbits=%d:' % (q, k, C or None, part, nor), s.StatusName(r))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    out = [[P for P in range(N) if s.Value(y[cls[P]][j])] for j in range(k)]
    for cc in out:
        ld = G.I[:, cc].sum(1); assert ld.min() >= 1 and (not C or ld.max() <= C)
    print('class sizes', sorted(len(cc) for cc in out))
    json.dump(out, open('frob_q%d_k%d_C%d_p%d.json' % (q, k, C, part), 'w'))
