"""Clause-family isolation for the q = 7, C = 4 UNSAT profiles (and the q = 9 controls).
Families: P = pencil constraints at V (fixed profile), LB = 'load >= 1' on each off-pencil line,
UB = 'load <= C' on each off-pencil line.  Tests: drop all LB, drop all UB; then a greedy deletion
of off-pencil rows (row = LB+UB of one line), keeping a row when deleting it makes the instance SAT
or UNKNOWN (time limit)."""
import sys, os, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from dp_plane import Plane


def instance(PL, C, prof, keep_lb, keep_ub):
    q = PL.F.q
    pool = IDPool(start_from=len(PL.pts) + 1)
    x = lambda i: i + 1
    cnf = CNF()
    V = PL.pidx[(0, 0, 1)]; L0 = PL.lines.index((1, 0, 0)); L1 = PL.lines.index((0, 1, 0))
    pencil = PL.thru[V]
    others = [j for j in pencil if j not in (L0, L1)]
    a1, a2, a3, nH = prof
    roles = [1] * (a1 - 1) + [2] * a2 + [3] * a3
    cnf.append([x(V)])
    for j in range(len(PL.lines)):
        if j in pencil:
            rest = [x(i) for i in PL.on[j] if i != V]
            k = 0 if j == L0 else (nH - 1 if j == L1 else roles[others.index(j)] - 1)
            cnf.extend(CardEnc.equals(lits=rest, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)
        else:
            lits = [x(i) for i in PL.on[j]]
            if j in keep_lb:
                cnf.append(lits)
            if j in keep_ub:
                cnf.extend(CardEnc.atmost(lits=lits, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses)
    return cnf


def solve(cnf, solver, T, fn):
    cnf.to_file(fn)
    r = subprocess.run(['nice', '-n', '19', solver, '-q', '-t', str(T), fn], capture_output=True, text=True).stdout
    return 'SAT' if 's SATISFIABLE' in r else ('UNSAT' if 's UNSATISFIABLE' in r else 'UNKNOWN')


if __name__ == '__main__':
    q, C = int(sys.argv[1]), int(sys.argv[2])
    prof = [int(t) for t in sys.argv[3].split(',')]
    solver, work, T = sys.argv[4], sys.argv[5], int(sys.argv[6])
    greedy = len(sys.argv) > 7 and sys.argv[7] == 'greedy'
    PL = Plane(q)
    V = PL.pidx[(0, 0, 1)]
    off = [j for j in range(len(PL.lines)) if j not in PL.thru[V]]
    fn = os.path.join(work, f'core_{q}_{C}.cnf')
    res = {'q': q, 'C': C, 'prof': prof}
    res['full'] = solve(instance(PL, C, prof, set(off), set(off)), solver, T, fn)
    res['no_LB'] = solve(instance(PL, C, prof, set(), set(off)), solver, T, fn)
    res['no_UB'] = solve(instance(PL, C, prof, set(off), set()), solver, T, fn)
    if greedy and res['full'] == 'UNSAT':
        keep = list(off)
        for j in list(off):
            trial = [k for k in keep if k != j]
            st = solve(instance(PL, C, prof, set(trial), set(trial)), solver, T, fn)
            if st == 'UNSAT':
                keep = trial
        res['greedy_core_rows'] = len(keep)
        res['off_rows'] = len(off)
        # direction-class profile of kept rows: lines through V partition off-pencil lines by their point on L0
        res['kept'] = keep
        # how kept rows meet the pencil: for each kept line, the loads pattern is not available (no model); record
        # which point of L0 (tangent) it passes through
        L0 = PL.lines.index((1, 0, 0))
        L0pts = set(PL.on[L0])
        hist = {}
        for j in keep:
            P = [i for i in PL.on[j] if i in L0pts][0]
            hist[str(PL.pts[P])] = hist.get(str(PL.pts[P]), 0) + 1
        res['kept_by_point_on_tangent'] = hist
    print(json.dumps(res))
