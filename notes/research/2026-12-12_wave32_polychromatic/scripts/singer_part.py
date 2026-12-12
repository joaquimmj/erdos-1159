# Partitions of PG(2,q) into k cap-C blocking sets that are invariant under the
# subgroup of order d of a Singer cycle (each class = union of orbits of that subgroup).
# usage: nice -n 19 python3 singer_part.py q d k C [time_limit]
import sys, json, itertools
import numpy as np
from pg import PG
from ortools.sat.python import cp_model

q, d, k, C = map(int, sys.argv[1:5]); TL = float(sys.argv[5]) if len(sys.argv) > 5 else 120
G = PG(q); F = G.F; N = G.N
assert N % d == 0


def apply(M, v):
    return tuple(int(F.add[F.add[F.mul[M[i][0], v[0]], F.mul[M[i][1], v[1]]], F.mul[M[i][2], v[2]]]) for i in range(3))


sing = None
for a, b, c in itertools.product(range(q), repeat=3):
    if c == 0:
        continue
    M = [[0, 0, c], [1, 0, b], [0, 1, a]]        # companion matrix of x^3 - a x^2 - b x - c
    v = (1, 0, 0); orb = []
    seen = set()
    for i in range(N):
        P = G.idx[G.normalize(v)]
        if P in seen:
            break
        seen.add(P); orb.append(P); v = apply(M, v)
    if len(orb) == N:
        sing = orb; break
assert sing is not None
pos = {P: i for i, P in enumerate(sing)}          # point -> exponent in Z_N
step = N // d                                     # subgroup of order d: translations by step
orbit_of = [pos[P] % step for P in range(N)]      # orbit index in 0..step-1

m = cp_model.CpModel()
y = [[m.NewBoolVar('') for j in range(k)] for o in range(step)]
for o in range(step):
    m.AddExactlyOne(y[o])
m.Add(y[0][0] == 1)
for l in G.Lpts:
    for j in range(k):
        e = sum(y[orbit_of[P]][j] for P in l)
        m.Add(e >= 1); m.Add(e <= C)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = TL; s.parameters.num_workers = 1
r = s.Solve(m)
print('q=%d d=%d k=%d C=%d:' % (q, d, k, C), s.StatusName(r))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    cls = [[P for P in range(N) if s.Value(y[orbit_of[P]][j])] for j in range(k)]
    for cc in cls:
        ld = G.I[:, cc].sum(1); assert ld.min() >= 1 and ld.max() <= C
    print('class sizes', [len(cc) for cc in cls])
    json.dump(cls, open('singer_part_q%d_d%d_k%d_C%d.json' % (q, d, k, C), 'w'))
