"""Char-3 calibration of the lower-edge question.
q = 9 : exact minimum of a (1..C)-set, C = 4..8, plain SAT with descending size bound (N = 91, fast).
q = 27: Frobenius-invariant (x -> x^3 coordinatewise) (1..C)-sets with |S| <= 2q+K, K in {-7, 0, 5}, C = 5..8,
        plus the descending minimum among Frobenius-invariant sets (time-limited).
Plane model and GF(q) tables: plane.py of the wave-42 memo (copied).  usage: charthree.py timeout_per_call"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import field, lines_of, loads
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool

def frob_orbits(q, F, e):
    """orbits of x -> x^e (Frobenius) on the point indices of plane.py"""
    def fr(a):
        r = 1
        for _ in range(e): r = F.mul[r][a]
        return r if a else 0
    def img(P):
        if P < q * q: x, y = divmod(P, q); return fr(x) * q + fr(y)
        if P < q * q + q: return q * q + fr(P - q * q)
        return P
    N = q * q + q + 1; seen = [-1] * N; orbs = []
    for P in range(N):
        if seen[P] >= 0: continue
        O = [P]; Q = img(P)
        while Q != P: O.append(Q); Q = img(Q)
        for R in O: seen[R] = len(orbs)
        orbs.append(O)
    return orbs, seen

def solve_orbits(L, orbs, seen, C, B, T):
    """SAT over orbit variables: loads in [1, C], weighted size <= B (repeated literals in a totalizer)."""
    pool = IDPool(start_from=len(orbs) + 1); cnf = CNF()
    for l in L:
        wl = [seen[P] + 1 for P in l]
        cnf.append(sorted(set(wl)))
        cnf.extend(CardEnc.atmost(wl, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses)
    wl = [i + 1 for i, O in enumerate(orbs) for _ in O]
    cnf.extend(CardEnc.atmost(wl, bound=B, vpool=pool, encoding=EncType.totalizer).clauses)
    import subprocess, tempfile
    fd, path = tempfile.mkstemp(suffix='.cnf'); os.close(fd); cnf.to_file(path)
    out = subprocess.run([os.environ.get('CADICAL', 'cadical'), '-q', '-t', str(max(1, int(T))), path],
                         capture_output=True, text=True).stdout
    os.unlink(path)
    st = next((l for l in out.splitlines() if l.startswith('s ')), 's UNKNOWN')
    if 'UNSAT' in st: return 'UNSAT', None
    if 'SATISFIABLE' not in st: return 'TIMEOUT', None
    pos = set(int(x) for l in out.splitlines() if l.startswith('v ') for x in l[2:].split() if int(x) > 0)
    m = [1 if (i + 1) in pos else -1 for i in range(len(orbs))]
    S = [P for i, O in enumerate(orbs) if m[i] > 0 for P in O]
    ld = loads(S, L); assert min(ld) >= 1 and max(ld) <= C and len(S) <= B
    return 'SAT', S

if __name__ == '__main__':
    T = float(sys.argv[1])
    # q = 9, exact minimum (trivial group: every point its own orbit)
    q = 9; F = field(q); L = lines_of(q, F); N = q * q + q + 1
    triv = [[P] for P in range(N)]; tseen = list(range(N))
    for C in range(4, 9):
        B = 2 * q + 5; best = None
        while True:
            st, S = solve_orbits(L, triv, tseen, C, B, T)
            if st != 'SAT': break
            best = len(S); B = best - 1
        print(f'q=9 C={C} min={best} last={st} (bound {B})', flush=True)
    # q = 27, Frobenius-invariant
    q = 27; F = field(q); L = lines_of(q, F)
    orbs, seen = frob_orbits(q, F, 3)
    print(f'q=27 Frobenius orbits: {len(orbs)} (sizes {sorted(set(map(len, orbs)))})', flush=True)
    for C in (8, 7, 6, 5):
        res = []
        for K in (5, 0, -7):
            st, S = solve_orbits(L, orbs, seen, C, 2 * q + K, T); res.append(f'K={K}:{st}' + (f'({len(S)})' if S else ''))
        B = 3 * q; best = None
        while True:
            st, S = solve_orbits(L, orbs, seen, C, B, T)
            if st != 'SAT': break
            best = len(S); B = best - 1
        print(f'q=27 C={C} ' + ' '.join(res) + f'  Frobenius-invariant min={best} (last call {st} at bound {B})', flush=True)
