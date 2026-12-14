"""CP-SAT: does PG(2,q) contain a (1..4)-set of size s?  Symmetry breaking (valid, PGL(3,q) is transitive
on ordered non-collinear triples and S has a 2+-secant through each of its points and a point off any line):
(0,0,1), (1,0,1), (0,1,1) in S.  Single worker, nice 19.

Usage: python3 sat_sizes.py q s [s ...] [--time T]  -> appends to ../data/sat_sizes.txt
"""
import sys, time
from pathlib import Path
from ortools.sat.python import cp_model
import pg

OUT = Path(__file__).resolve().parent.parent / 'data' / 'sat_sizes.txt'


def run(P, s, tl):
    m = cp_model.CpModel()
    X = [m.NewBoolVar(f'x{i}') for i in range(P.N)]
    for L in P.lines:
        ex = sum(X[int(i)] for i in L)
        m.Add(ex >= 1); m.Add(ex <= 4)
    m.Add(sum(X) == s)
    for v in ((0, 0, 1), (1, 0, 1), (0, 1, 1)):
        m.Add(X[P.index(v)] == 1)
    sol = cp_model.CpSolver()
    sol.parameters.num_search_workers = 1
    sol.parameters.max_time_in_seconds = tl
    t0 = time.time()
    st = sol.Solve(m)
    return sol.StatusName(st), round(time.time() - t0, 1)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:]]
    tl = 120.0
    if '--time' in args:
        i = args.index('--time'); tl = float(args[i + 1]); del args[i:i + 2]
    q = int(args[0]); P = pg.PG2(q)
    for s in map(int, args[1:]):
        st, t = run(P, s, tl)
        line = f'q={q} s={s} u={s - 2 * q} status={st} time={t}s limit={tl}s'
        print(line, flush=True)
        with open(OUT, 'a') as f:
            f.write(line + '\n')
