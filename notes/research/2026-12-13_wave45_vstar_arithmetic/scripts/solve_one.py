"""Decide one pencil profile (q, sigma, a) of a (1..4)-set, with an LRAT certificate when UNSAT.

usage: python3 solve_one.py q sigma a1,a2,a3,a4 T BIN WORK [card] [cube=u1,u2,...] [solver=cadical|kissat]
  card : add the (implied) cardinality constraint |S| = s (totalizer) as redundant clauses.
  cube : extra unit literals (variables = point index + 1) appended as unit clauses.
BIN holds cadical, lrat-check, kissat; WORK is a scratch directory (CNF and proofs are written
there, never into the repository).  Output: one line with verdict, times, sha256 of CNF and proof.
SAT models are re-checked by check.py (independent load count); UNSAT proofs by lrat-check.
"""
import sys, os, subprocess, time, hashlib
from pysat.card import CardEnc, EncType
from ladder_cnf import build
from check import check, read_model
from profiles import profiles
from plane import Plane

_PL = {}


def plane(q):
    if q not in _PL:
        _PL[q] = Plane(q)
    return _PL[q]


def sha(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def make(q, sigma, a, card=False, cube=()):
    P = plane(q)
    _, cnf = build(q, sigma, a, P=P)
    s = sum((k + 1) * a[k] for k in range(4)) - q * sigma
    if card:
        enc = CardEnc.equals(list(range(1, P.N + 1)), bound=s, top_id=cnf.nv,
                             encoding=EncType.totalizer)
        cnf.extend(enc.clauses)
    for u in cube:
        cnf.append([u])
    return P, cnf, s


def run(q, sigma, a, T, BIN, WORK, card=False, cube=(), solver='cadical', tag=None, keep=False):
    P, cnf, s = make(q, sigma, a, card, cube)
    tag = tag or 'q%d_s%d_a%s%s' % (q, sigma, '-'.join(map(str, a)), '_card' if card else '')
    fn = os.path.join(WORK, tag + '.cnf')
    prf = os.path.join(WORK, tag + '.lrat')
    log = os.path.join(WORK, tag + '.log')
    cnf.to_file(fn)
    h = sha(fn)
    t0 = time.time()
    if solver == 'cadical':
        cmd = ['nice', '-n', '19', 'timeout', str(T), os.path.join(BIN, 'cadical'),
               '--lrat', '--no-binary', fn, prf]
    else:
        cmd = ['nice', '-n', '19', 'timeout', str(T), os.path.join(BIN, 'kissat'), '-q', fn]
    with open(log, 'w') as fo:
        subprocess.run(cmd, stdout=fo, stderr=subprocess.STDOUT)
    t1 = time.time()
    st = [l for l in open(log) if l.startswith('s ')]
    st = st[0].strip() if st else 's UNKNOWN'
    out = dict(q=q, sigma=sigma, a=a, s=s, cnf_sha=h, solve=t1 - t0, tag=tag)
    if st == 's UNSATISFIABLE' and solver == 'cadical':
        r2 = subprocess.run(['nice', '-n', '19', 'timeout', str(4 * T), os.path.join(BIN, 'lrat-check'),
                             fn, prf], capture_output=True, text=True)
        ok = 's VERIFIED' in r2.stdout or 'c VERIFIED' in r2.stdout
        out.update(verdict='UNSAT', cert='LRAT-VERIFIED' if ok else 'LRAT-NOT-VERIFIED',
                   check=time.time() - t1, proof_sha=sha(prf), proof_bytes=os.path.getsize(prf))
    elif st == 's UNSATISFIABLE':
        out.update(verdict='UNSAT', cert='none(kissat)')
    elif st == 's SATISFIABLE':
        lits = read_model(log)
        try:
            S, loads = check(q, lits, sigma, a)
        except AssertionError:
            from pysat.solvers import Solver
            with Solver(name='cadical195', bootstrap_with=cnf.clauses) as sv:
                assert sv.solve()
                lits = set(l for l in sv.get_model() if l > 0)
            S, loads = check(q, lits, sigma, a)
        with open(os.path.join(WORK, tag + '.set'), 'w') as fo:
            fo.write(' '.join(str(P.pts[i]) for i in sorted(S)) + '\n')
        out.update(verdict='SAT', size=len(S), t=[loads.count(k) for k in range(1, 5)],
                   set=' '.join(str(P.pts[i]) for i in sorted(S)))
    else:
        out.update(verdict='UNKNOWN')
    if not keep:
        for f in (prf,):
            try:
                os.remove(f)
            except OSError:
                pass
    return out


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    T, BIN, WORK = int(sys.argv[4]), sys.argv[5], sys.argv[6]
    card = 'card' in sys.argv[7:]
    keep = 'keep' in sys.argv[7:]
    cube = ()
    solver = 'cadical'
    for x in sys.argv[7:]:
        if x.startswith('cube='):
            cube = tuple(int(t) for t in x[5:].split(','))
        if x.startswith('solver='):
            solver = x[7:]
    print(run(q, sigma, a, T, BIN, WORK, card, cube, solver, keep=keep), flush=True)
