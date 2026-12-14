"""Enumerate minimal (1..C)-blocking sets of PG(2,q) with |S| <= K up to collineation (PGammaL).
Isomorph rejection: S is forced to contain the standard frame; after each new class all its images that
contain the standard frame (one per ordered frame of S, mod stabiliser) are blocked.  A final UNSAT verdict
(CaDiCaL, no DRAT) means the list is complete for |S| <= K.
usage: python3 classify.py q C K timelimit_s out.jsonl [minsize]"""
import sys, json, time, threading
import numpy as np
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
import geo

q, C, K, TL, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
kmin = int(sys.argv[6]) if len(sys.argv) > 6 else 0
P = geo.Plane(q); N = P.N
pool = IDPool(start_from=N + 1)
x = lambda j: int(j) + 1
cl = []
for l in range(N):
    L = [x(j) for j in P.lines[l]]
    cl.append(L)
    cl += CardEnc.atmost(L, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
# minimality: every point of S on a tangent line
for j in range(N):
    ors = [-x(j)]
    for l in P.pt_lines[j]:
        y = pool.id(('t', l, j)); ors.append(y)
        for k in P.lines[l]:
            if k != j: cl.append([-y, -x(k)])
    cl.append(ors)
cl += CardEnc.atmost([x(j) for j in range(N)], bound=K, vpool=pool, encoding=EncType.totalizer).clauses
if kmin:
    cl += CardEnc.atleast([x(j) for j in range(N)], bound=kmin, vpool=pool, encoding=EncType.totalizer).clauses
fr = P.std_frame()
for f in fr: cl.append([x(f)])
fr = set(int(f) for f in fr)
s = Cadical195(bootstrap_with=cl)
t0 = time.time(); ncls = 0; status = 'COMPLETE'
fo = open(out, 'w')
while True:
    rem = TL - (time.time() - t0)
    if rem <= 0: status = 'TIMEOUT'; break
    timer = threading.Timer(rem, s.interrupt); timer.start()
    r = s.solve_limited(expect_interrupt=True)
    timer.cancel()
    if r is None: status = 'TIMEOUT'; s.clear_interrupt(); break
    if r is False: break
    m = s.get_model()
    S = [int(j) for j in range(N) if m[j] > 0]
    imgs, nfr, stab = P.frame_images(S)
    for I in imgs:
        s.add_clause([-x(j) for j in I if j not in fr])
    ncls += 1
    rec = dict(q=q, C=C, size=len(S), S=S, stab=stab, nframes=nfr, nimages=len(imgs), t=round(time.time() - t0, 1))
    fo.write(json.dumps(rec) + '\n'); fo.flush()
    print(ncls, len(S), 'stab', stab, 'loads', np.bincount(P.loads(S)).tolist(), round(time.time() - t0, 1), flush=True)
fo.write(json.dumps(dict(status=status, q=q, C=C, K=K, nclasses=ncls, time=round(time.time() - t0, 1))) + '\n')
print(status, ncls, round(time.time() - t0, 1))
