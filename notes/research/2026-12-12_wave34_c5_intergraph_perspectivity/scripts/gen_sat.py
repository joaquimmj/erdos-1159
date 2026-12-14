"""Randomised SAT generation of two-graph witnesses in PG(2,q) (q = p or p^r).

Shape (as in wave 33, sat_shape.py twograph): S blocking, every line load <= C, every affine
vertical line x = c carries 1 or 2 affine points of S.  Points at infinity are free.
Randomisation per run (seed): random renaming of the point variables, random clause order,
random initial phases (CaDiCaL 1.9.5 via pysat set_phases).  One solve per process; the caller
enforces a wall-clock limit with an outer `timeout`.

Point encoding: affine (x,y) -> x*q+y, (1:m:0) -> q*q+m, (0:1:0) -> q*q+q.
Usage: python3 gen_sat.py p r C seed   -> prints one JSON line {q,p,r,C,seed,S,time} or nothing.
"""
import sys, json, time, random
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from gf import GF


def lines(F):
    q = F.q
    L = []
    for m in range(q):
        for b in range(q):
            L.append([x * q + int(F.ADD[F.MUL[m, x], b]) for x in range(q)] + [q * q + m])
    for c in range(q):
        L.append([c * q + y for y in range(q)] + [q * q + q])
    L.append([q * q + m for m in range(q)] + [q * q + q])
    return L


def main():
    p, r, C, seed = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    F = GF(p, r)
    q = F.q
    N = q * q + q + 1
    perm = list(range(1, N + 1))
    rng.shuffle(perm)
    var = lambda i: perm[i]
    pool = IDPool(start_from=N + 1)
    cls = []
    for ln in lines(F):
        lits = [var(i) for i in ln]
        cls.append(lits)
        cls += CardEnc.atmost(lits, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
    for c in range(q):
        lits = [var(c * q + y) for y in range(q)]
        cls.append(lits)
        cls += CardEnc.atmost(lits, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses
    rng.shuffle(cls)
    s = Solver(name="cadical195", bootstrap_with=cls)
    try:
        s.set_phases([v if rng.random() < 0.5 else -v for v in range(1, N + 1)])
    except Exception:
        pass
    t = time.time()
    res = s.solve()
    dt = time.time() - t
    if res:
        model = s.get_model()
        pos = set(l for l in model if l > 0)
        S = [i for i in range(N) if var(i) in pos]
        print(json.dumps(dict(q=q, p=p, r=r, C=C, seed=seed, S=S, time=round(dt, 2))))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
