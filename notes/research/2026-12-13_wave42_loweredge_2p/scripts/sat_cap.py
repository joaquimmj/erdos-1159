"""Size-capped SAT instance: (1..C)-set in PG(2,p) with |S| <= smax.  Symmetry breaking: some line has >= 3 points
(always, see below); PGL(3,p) is transitive on collinear ordered triples, so we fix the three
points (0,0), (0,1), (0,2) on the line x = 0.  Writes DIMACS (for an external DRAT run) and solves with
pysat's CaDiCaL under a time limit.  Usage: sat_cap.py p C smax seconds [cnf_out]"""
import sys, os, time, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import lines_of, loads
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver
p, C, smax, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
Ls = lines_of(p); N = len(Ls)
pool = IDPool(start_from=N+1); cnf = CNF()
v = lambda P: P+1
for l in Ls:
    cnf.append([v(P) for P in l])
    cnf.extend(CardEnc.atmost([v(P) for P in l], bound=C, vpool=pool, encoding=EncType.seqcounter).clauses)
cnf.extend(CardEnc.atmost([v(P) for P in range(N)], bound=smax, vpool=pool, encoding=EncType.totalizer).clauses)
# Symmetry breaking (valid for every size): a blocking set with all loads in {1,2} would satisfy
# t1+t2 = N, t1+2t2 = s(p+1), 2t2 = s(s-1), i.e. s^2-(2p+3)s+2N = 0, whose discriminant -4p^2+4p+1 < 0.
# So some line carries >= 3 points, and PGL(3,p) is transitive on collinear ordered triples.
for P in (0*p+0, 0*p+1, 0*p+2): cnf.append([v(P)])
print('p=%d C=%d |S|<=%d vars=%d clauses=%d' % (p, C, smax, pool.top, len(cnf.clauses)), flush=True)
import subprocess, tempfile
cnfpath = sys.argv[5] if len(sys.argv) > 5 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'cap_p%d_C%d_s%d.cnf' % (p, C, smax))
cnf.to_file(cnfpath)
# external CaDiCaL (path from $CADICAL, default 'cadical' on PATH), wall-clock limit -t
t0 = time.time()
out = subprocess.run([os.environ.get('CADICAL', 'cadical'), '-q', '-t', str(int(T)), cnfpath], capture_output=True, text=True).stdout
status = [l for l in out.splitlines() if l.startswith('s ')]
print('result:', status[0] if status else 'UNKNOWN (time limit)', '%.0fs' % (time.time()-t0))
if status and 'UNSAT' not in status[0]:
    lits = [int(x) for l in out.splitlines() if l.startswith('v ') for x in l[2:].split()]
    S = [x-1 for x in lits if 0 < x <= N]
    ld = loads(S, Ls); print('|S|=%d loads in [%d,%d]' % (len(S), min(ld), max(ld)))
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'sat_p%d_C%d_s%d.txt' % (p, C, len(S))), 'w').write('\n'.join(map(str, S)) + '\n')
