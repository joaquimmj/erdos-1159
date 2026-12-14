"""Exact-minimum instances for (1..C)-sets in PG(2,p), p prime: does a MINIMAL blocking set S with |S| = s and all
loads <= C exist?  (A minimum-size (1..C)-set is a minimal blocking set, so min m(p,C) = smallest s with SAT.)

Case split on m = max load (3 <= m <= C). Symmetry breaking, valid because:
  * a max-load line L0 can be moved to z = 0 (PGL(3,p) is line-transitive), and its stabiliser induces PGL(2,p) on
    L0, which is sharply 3-transitive, so (1:0:0), (0:1:0), (1:1:0) in S (m >= 3);
  * the perspectivities with axis L0 fix L0 pointwise and are transitive on affine points, so (0,0) in S.
Constraints: every line load in [1, m], load(L0) = m, |S| = s exactly, and (Blokhuis-Brouwer, minimal sets)
every point of S lies on >= 2p+1-s tangent lines. The moment inequality
  sum_L (m - x_L)(x_L - 1) = m s(p+1) - s(s-1) - m(p^2+p+1) >= 0
is checked first; if it fails the case is closed by counting (no SAT call).
Writes DIMACS; solves with CaDiCaL ($CADICAL) and, on UNSAT, writes a DRAT proof and checks it with drat-trim
($DRATTRIM).  usage: exact_min.py p C s m timeout [--drat]"""
import sys, os, subprocess, time
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')

def plane(p):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    idx = {}
    for i, v in enumerate(pts): idx[v] = i
    lines = [[i for i, v in enumerate(pts) if (L[0] * v[0] + L[1] * v[1] + L[2] * v[2]) % p == 0] for L in pts]
    return pts, idx, lines

def build(p, C, s, m):
    pts, idx, lines = plane(p); N = len(pts)
    pool = IDPool(start_from=N + 1); cnf = CNF(); v = lambda P: P + 1
    L0 = idx[(0, 0, 1)]                      # dual coords (0,0,1): the line z = 0
    assert set(lines[L0]) == set(range(p * p, N))
    for P in (idx[(1, 0, 0)], idx[(0, 1, 0)], idx[(1, 1, 0)], idx[(0, 0, 1)]): cnf.append([v(P)])
    e = {}
    for li, l in enumerate(lines):
        lits = [v(P) for P in l]
        cnf.append(lits)
        bound = m
        cnf.extend(CardEnc.atmost(lits, bound=bound, vpool=pool, encoding=EncType.seqcounter).clauses)
        if li == L0:
            cnf.extend(CardEnc.atleast(lits, bound=m, vpool=pool, encoding=EncType.seqcounter).clauses)
        e[li] = pool.id(('tan', li))
        for a, b in combinations(lits, 2): cnf.append([-e[li], -a, -b])   # e_L -> load <= 1
    lines_through = [[] for _ in range(N)]
    for li, l in enumerate(lines):
        for P in l: lines_through[P].append(li)
    t0 = 2 * p + 1 - s
    if t0 > 0:
        for P in range(N):
            enc = CardEnc.atleast([e[li] for li in lines_through[P]], bound=t0, vpool=pool, encoding=EncType.seqcounter)
            for c in enc.clauses: cnf.append(c + [-v(P)])
    cnf.extend(CardEnc.equals([v(P) for P in range(N)], bound=s, vpool=pool, encoding=EncType.totalizer).clauses)
    return cnf, pts, lines

def moment_ok(p, s, m):
    return m * s * (p + 1) - s * (s - 1) - m * (p * p + p + 1) >= 0

if __name__ == '__main__':
    p, C, s, m = map(int, sys.argv[1:5]); T = int(sys.argv[5]); drat = '--drat' in sys.argv
    tag = f'p{p}_C{C}_s{s}_m{m}'
    if not moment_ok(p, s, m):
        print(f'{tag} CLOSED-BY-MOMENT ({m}*s*(p+1)-s(s-1)-{m}N < 0)', flush=True); sys.exit()
    t = time.time(); cnf, pts, lines = build(p, C, s, m)
    path = os.path.join(os.environ.get('CNFDIR', DATA), f'exact_{tag}.cnf'); cnf.to_file(path)
    cmd = [os.environ.get('CADICAL', 'cadical'), '-q', '-t', str(T), path]
    proof = path[:-4] + '.drat'
    if drat: cmd += [proof]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    st = next((l for l in out.splitlines() if l.startswith('s ')), 's UNKNOWN')
    msg = f'{tag} vars={cnf.nv} clauses={len(cnf.clauses)} {st[2:]} solve={time.time() - t:.0f}s'
    if 'UNSAT' not in st and 'SATISFIABLE' in st:
        lits = [int(x) for l in out.splitlines() if l.startswith('v ') for x in l[2:].split()]
        S = [x - 1 for x in lits if 0 < x <= len(pts)]
        ld = [sum(1 for P in l if P in set(S)) for l in lines]
        assert len(S) == s and min(ld) >= 1 and max(ld) <= m
        open(os.path.join(DATA, f'exact_{tag}_SAT.txt'), 'w').write('\n'.join('%d %d %d' % pts[P] for P in S) + '\n')
        msg += f' witness written, loads in [{min(ld)},{max(ld)}]'
    if drat and 'UNSAT' in st:
        t2 = time.time()
        r = subprocess.run([os.environ.get('DRATTRIM', 'drat-trim'), path, proof, '-t', str(4 * T)], capture_output=True, text=True).stdout
        ver = 'DRAT VERIFIED' if 's VERIFIED' in r else 'DRAT NOT VERIFIED'
        msg += f' {ver} check={time.time() - t2:.0f}s'
    if drat and os.path.exists(proof): os.unlink(proof)
    if os.path.exists(path) and 'KEEPCNF' not in os.environ: os.unlink(path)
    print(msg, flush=True)
