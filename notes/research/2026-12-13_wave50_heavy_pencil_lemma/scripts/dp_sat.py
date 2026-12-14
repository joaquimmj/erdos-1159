"""SAT test of essential-point HPL_in at small q (W50-heavy-pencil-lemma, deepen).

Instance E(q, C, hmax, extra):
  S subset of PG(2,q), every line has load in [1, C];
  V = (0,0,1) in S;  L0 = [1,0,0] (x = 0) is a tangent at V (load exactly 1);
  L1 = [0,1,0] (y = 0) is the only line through V allowed load >= 4 (load <= C if hmax = 1, <= 3 if hmax = 0);
  every other line through V has load <= 3.
WLOG: the stabiliser of V in PGL(3,q) induces PGL(2,q) on the pencil at V, which is 3-transitive,
so any (tangent, heavy line) pair can be moved to (L0, L1).  Minimality is free (see deepen.md, Lemma M).
Optional extra constraints (for clause-family isolation):
  'prof:a1,a2,a3,nH'  fix the full pencil profile at V (number of lines of load 1,2,3 and the load of L1),
                      lines assigned in a fixed order (only the first three assignments are WLOG);
  'size:s'            |S| = s exactly.
"""
import sys, os, subprocess, json, time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dp_plane import Plane


def build(PL, C, hmax, extra=(), sym=()):
    q = PL.F.q
    pool = IDPool(start_from=len(PL.pts) + 1)
    x = lambda i: i + 1
    cnf = CNF()
    V = PL.pidx[(0, 0, 1)]
    L0 = PL.lines.index((1, 0, 0))
    L1 = PL.lines.index((0, 1, 0))
    pencil = PL.thru[V]
    cnf.append([x(V)])
    enc = EncType.seqcounter

    def atmost(lits, k):
        if k >= len(lits):
            return
        if k == 0:
            for l in lits:
                cnf.append([-l])
            return
        c = CardEnc.atmost(lits=lits, bound=k, vpool=pool, encoding=enc)
        cnf.extend(c.clauses)

    def equals(lits, k):
        c = CardEnc.equals(lits=lits, bound=k, vpool=pool, encoding=enc)
        cnf.extend(c.clauses)
    prof = None
    size = None
    for e in extra:
        if e.startswith('prof:'):
            prof = [int(t) for t in e[5:].split(',')]
        if e.startswith('size:'):
            size = int(e[5:])
    others = [j for j in pencil if j not in (L0, L1)]
    if prof is not None:
        a1, a2, a3, nH = prof
        assert a1 >= 1 and a1 + a2 + a3 + 1 == q + 1
        # L0 tangent, L1 load nH, then a1-1 tangents, a2 2-secants, a3 3-secants in the order of `others`
        roles = [1] * (a1 - 1) + [2] * a2 + [3] * a3
    for j in range(len(PL.lines)):
        lits = [x(i) for i in PL.on[j]]
        if j in pencil:
            rest = [x(i) for i in PL.on[j] if i != V]
            if j == L0:
                atmost(rest, 0)
            elif j == L1:
                if prof is not None:
                    equals(rest, prof[3] - 1)
                else:
                    atmost(rest, (C if hmax else 3) - 1)
            else:
                if prof is not None:
                    equals(rest, roles[others.index(j)] - 1)
                else:
                    atmost(rest, 2)
        else:
            cnf.append(lits)
            atmost(lits, C)
    if size is not None:
        equals([x(i) for i in range(len(PL.pts))], size)
    # optional symmetry: S invariant under diagonal collineations diag(al, be, 1) (fix V, L0, L1)
    F = PL.F
    for (al, be) in sym:
        for i, P in enumerate(PL.pts):
            Q = PL.norm((F.mul[al][P[0]], F.mul[be][P[1]], P[2]))
            k = PL.pidx[Q]
            if k != i:
                cnf.append([-x(i), x(k)]); cnf.append([x(i), -x(k)])
    return cnf, V, L0, L1


def check_solution(PL, S, C, V, L0, L1, hmax):
    q = PL.F.q
    Sset = set(S)
    loads = [sum(1 for i in l if i in Sset) for l in PL.on]
    assert min(loads) >= 1 and max(loads) <= C, (min(loads), max(loads))
    assert V in Sset and loads[L0] == 1
    pen = sorted(loads[j] for j in PL.thru[V])
    h4 = sum(1 for t in pen if t >= 4)
    assert h4 <= hmax
    return loads, pen


def minimalise(PL, S, V):
    """Greedy: remove non-essential points other than V until minimal. Keeps loads in [1, C]."""
    Sset = set(S)
    loads = [sum(1 for i in l if i in Sset) for l in PL.on]
    changed = True
    while changed:
        changed = False
        for P in sorted(Sset):
            if P == V:
                continue
            if all(loads[j] >= 2 for j in PL.thru[P]):
                Sset.remove(P)
                for j in PL.thru[P]:
                    loads[j] -= 1
                changed = True
    ess = all(any(loads[j] == 1 for j in PL.thru[P]) for P in Sset)
    return sorted(Sset), ess


def profile_report(PL, S, V, C):
    Sset = set(S)
    loads = [sum(1 for i in l if i in Sset) for l in PL.on]
    pen = [loads[j] for j in PL.thru[V]]
    a = [pen.count(i) for i in range(1, C + 1)]
    s = len(S)
    q = PL.F.q
    h4 = sum(a[3:])
    u = len(pen) - a[2]
    bound_B = (2 + (C - 2) * h4) if s <= 2 * q + 1 else (2 * q + 2 - s + (C - 2) * h4)
    essential = [P for P in S if any(loads[j] == 1 for j in PL.thru[P])]
    h4ess = min(sum(1 for j in PL.thru[P] if loads[j] >= 4) for P in essential)
    return dict(s=s, a=a, h4=h4, u=u, thmB_bound=bound_B, thmB_ok=u <= bound_B,
                maxload=max(loads), minload=min(loads), n_ess=len(essential), min_h4_ess=h4ess)


def run(q, C, hmax, extra=(), timeout=600, workdir='.', tag=None, solver_bin=None, drat_bin=None, proof=True, sym=()):
    PL = Plane(q)
    cnf, V, L0, L1 = build(PL, C, hmax, extra, sym)
    tag = tag or f'q{q}_C{C}_h{hmax}' + ''.join('_' + e.replace(':', '').replace(',', '-') for e in extra) + ''.join(f'_g{a}-{b}' for a, b in sym)
    fn = os.path.join(workdir, tag + '.cnf')
    cnf.to_file(fn)
    pf = os.path.join(workdir, tag + '.drat')
    cmd = ['nice', '-n', '19', solver_bin, '-q', '-t', str(timeout)]
    if proof:
        cmd += ['--no-binary', fn, pf]
    else:
        cmd += [fn]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    out = r.stdout
    res = dict(q=q, C=C, hmax=hmax, extra=list(extra), sym=[list(t) for t in sym], nvars=cnf.nv, nclauses=len(cnf.clauses), time=round(dt, 2))
    if 's SATISFIABLE' in out:
        lits = []
        for line in out.splitlines():
            if line.startswith('v '):
                lits += [int(t) for t in line[2:].split()]
        S = [l - 1 for l in lits if 0 < l <= len(PL.pts)]
        check_solution(PL, S, max(C, 1), V, L0, L1, hmax)
        res['status'] = 'SAT'
        res['raw'] = profile_report(PL, S, V, C)
        Sm, ess = minimalise(PL, S, V)
        res['minimal'] = profile_report(PL, Sm, V, C)
        res['minimal']['all_essential'] = ess
        res['set'] = [PL.pts[i] for i in Sm]
        if proof and os.path.exists(pf):
            os.remove(pf)
    elif 's UNSATISFIABLE' in out:
        res['status'] = 'UNSAT'
        if proof and drat_bin:
            t1 = time.time()
            d = subprocess.run(['nice', '-n', '19', drat_bin, fn, pf, '-t', str(4 * timeout)], capture_output=True, text=True)
            res['drat'] = 'VERIFIED' if 's VERIFIED' in d.stdout else 'FAILED:' + d.stdout[-200:]
            res['drat_time'] = round(time.time() - t1, 2)
            res['proof_bytes'] = os.path.getsize(pf)
            os.remove(pf)
    else:
        res['status'] = 'UNKNOWN'
        if proof and os.path.exists(pf):
            os.remove(pf)
    return res


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('q', type=int)
    ap.add_argument('C', type=int)
    ap.add_argument('hmax', type=int)
    ap.add_argument('--extra', nargs='*', default=[])
    ap.add_argument('--timeout', type=int, default=300)
    ap.add_argument('--workdir', default='.')
    ap.add_argument('--solver', required=True)
    ap.add_argument('--drat', default=None)
    ap.add_argument('--out', default=None)
    ap.add_argument('--sym', nargs='*', default=[], help='al,be pairs (field element indices) for diag(al,be,1)')
    a = ap.parse_args()
    res = run(a.q, a.C, a.hmax, tuple(a.extra), a.timeout, a.workdir, solver_bin=a.solver, drat_bin=a.drat,
              sym=tuple(tuple(int(t) for t in z.split(',')) for z in a.sym))
    s = json.dumps(res)
    print(s)
    if a.out:
        with open(a.out, 'a') as f:
            f.write(s + '\n')
