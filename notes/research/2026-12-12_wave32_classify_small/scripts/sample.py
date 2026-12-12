"""Sample minimal (1..C)-blocking sets of PG(2,q): CaDiCaL with random phases (optionally |S| <= K), then
random greedy minimalisation.  Appends to out.jsonl.  usage: python3 sample.py q C nsamples seed out.jsonl [K|0] [kmin]
Run under an external `timeout`; every record is flushed as soon as found."""
import sys, json, random, time
import numpy as np
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
import geo

q, C, n, seed, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
K = int(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] != '0' else None
kmin = int(sys.argv[7]) if len(sys.argv) > 7 else 0
rng = random.Random(seed)
P = geo.Plane(q); N = P.N
pool = IDPool(start_from=N + 1)
cl = []
for l in range(N):
    L = [int(j) + 1 for j in P.lines[l]]
    cl.append(L)
    cl += CardEnc.atmost(L, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
# minimality: every chosen point lies on a tangent line
for j in range(N):
    ors = [-(int(j) + 1)]
    for l in P.pt_lines[j]:
        y = pool.id(('t', int(l), int(j))); ors.append(y)
        for k in P.lines[l]:
            if k != j: cl.append([-y, -(int(k) + 1)])
    cl.append(ors)
if kmin:
    cl += CardEnc.atleast(list(range(1, N + 1)), bound=kmin, vpool=pool, encoding=EncType.totalizer).clauses
if K:
    cl += CardEnc.atmost(list(range(1, N + 1)), bound=K, vpool=pool, encoding=EncType.totalizer).clauses

def minimalise(S):
    S = list(S); rng.shuffle(S)
    ld = P.loads(S); cur = set(S)
    for j in S:
        if all(ld[l] >= 2 for l in P.pt_lines[j]):
            cur.discard(j); ld[P.pt_lines[j]] -= 1
    return sorted(int(j) for j in cur)

fo = open(out, 'a'); t0 = time.time()
for it in range(n):
    s = Cadical195(bootstrap_with=cl)
    dens = rng.uniform(0.1, 0.4)
    s.set_phases([(j if rng.random() < dens else -j) for j in range(1, N + 1)])
    if not s.solve(): print('UNSAT'); break
    m = s.get_model(); s.delete()
    S = [j for j in range(N) if m[j] > 0]
    M = minimalise(S)
    ld = P.loads(M); assert ld.min() >= 1 and ld.max() <= C
    fo.write(json.dumps(dict(q=q, C=C, size=len(M), S=M, src='sat-sample', seed=seed, it=it)) + '\n'); fo.flush()
    print(it, len(S), '->', len(M), round(time.time() - t0, 1), flush=True)
