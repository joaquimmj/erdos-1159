"""Exact decision of (1..4)-set sizes s in PG(2,9) by CNF + CaDiCaL + DRAT check (drat-trim).

Symmetry breaking (proof in deepen.md, Section 2.1).  No (1..3)-set exists for q >= 5 (moments), and for
s in {16,17,21,24,25} the moments give 4*t4 > s, so some P in S lies on two 4-secants L1, L2.  The stabiliser of
(P, L1, L2) in PGL(3,q) is {(x,y,z) -> (ax, by, cx+dy+z)}; it acts on L1-{P} and on L2-{P} independently and
2-transitively.  Normal form: P = (0,0,1), L1: y=0, L2: x=0, both with exactly 4 points of S, and
(1,0,1), (1,0,0), (0,1,1), (0,1,0) in S.

Usage: python3 deepen_sat9.py OUTDIR s [s ...]   (needs CADICAL and DRATTRIM env vars = solver paths)
Writes OUTDIR/q9_s{s}_m{m}.cnf, runs the solver with a DRAT proof, checks it, prints a summary line.
"""
import os, sys, subprocess, time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
import pg

q = 9


def build(P, s, m):
    pool = IDPool(start_from=P.N + 1)
    X = [i + 1 for i in range(P.N)]
    cnf = CNF()
    for j, L in enumerate(P.lines):
        lits = [X[int(i)] for i in L]
        cnf.append(lits)                                  # >= 1
        e = CardEnc.atmost(lits, bound=4, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(e.clauses)
    for Lc in ((0, 1, 0), (1, 0, 0)):                    # lines y=0, x=0 are 4-secants
        lits0 = [X[int(i)] for i in P.lines[P.index(Lc)]]
        e = CardEnc.atleast(lits0, bound=4, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(e.clauses)
    e = CardEnc.equals(X, bound=s, vpool=pool, encoding=EncType.totalizer)
    cnf.extend(e.clauses)
    for v in ((0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 1, 1), (0, 1, 0)):
        cnf.append([X[P.index(v)]])
    return cnf


if __name__ == '__main__':
    out = sys.argv[1]; sizes = list(map(int, sys.argv[2:]))
    CAD = os.environ['CADICAL']; DT = os.environ['DRATTRIM']
    P = pg.PG2(q)
    for s in sizes:
        for m in (4,):
            f = os.path.join(out, f'q9_s{s}_m{m}.cnf'); pr = f[:-4] + '.drat'
            cnf = build(P, s, m); cnf.to_file(f)
            t0 = time.time()
            r = subprocess.run(['nice', '-n', '19', 'timeout', os.environ.get('TL', '300'), CAD, '-q', '--no-binary', f, pr], capture_output=True, text=True)
            ts = r.stdout.strip().splitlines()
            status = [l for l in ts if l.startswith('s ')]
            t1 = time.time()
            print(f'  solver done: {status} cpu-wall={time.time()-t0:.1f}s', flush=True)
            if status and 'UNSAT' in status[0]:
                c = subprocess.run(['nice', '-n', '19', DT, f, pr, '-t', '20000'], capture_output=True, text=True)
                os.remove(pr)
                ver = 'VERIFIED' if 's VERIFIED' in c.stdout else 'NOT-VERIFIED'
            else:
                ver = '-'
            print(f'q=9 s={s} m={m} vars={cnf.nv} clauses={len(cnf.clauses)} result={status} drat={ver} wall={time.time()-t0:.1f}s', flush=True)
