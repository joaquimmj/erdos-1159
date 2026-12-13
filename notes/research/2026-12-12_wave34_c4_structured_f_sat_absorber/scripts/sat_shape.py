"""SAT experiments (pysat, CaDiCaL 1.9.5; the internal interrupt does not stop this solver, so run under an outer `timeout`) on two shapes suggested by the fixed-characteristic constructions.

mode 'twograph': S in PG(2,q) blocking with all loads <= C, and every affine vertical line x = c
   carries 1 or 2 points of S (S affine part = union of two graphs of functions F_q -> F_q;
   points at infinity unrestricted).  q prime here (q = p).  Field = Z/p.
mode 'subsetB': q = 2^r, look for a blocking subset of construction B with all loads <= C.
mode 'fixedf' (wave 34): fixed structured f, g solved by SAT (one-hot columns, at-least-one clauses on the
   lines missing graph(f), sequential-counter caps C - a(L)); implemented in fixedf.py.
Usage: python3 sat_shape.py twograph p C timeout_s | subsetB r C timeout_s | fixedf q FNAME C [seed]"""
import sys, time, threading
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool


def lines_prime(p):
    # points: affine (x,y) -> x*p+y ; (1:m:0) -> p*p+m ; (0:1:0) -> p*p+p
    L = []
    for m in range(p):
        for b in range(p):
            L.append([x * p + (m * x + b) % p for x in range(p)] + [p * p + m])
    for c in range(p):
        L.append([c * p + y for y in range(p)] + [p * p + p])
    L.append([p * p + m for m in range(p)] + [p * p + p])
    return L


def solve(clauses_fn, nvars, timeout):
    pool = IDPool(start_from=nvars + 1)
    cls = clauses_fn(pool)
    s = Solver(name="cadical195", bootstrap_with=cls)
    timer = threading.Timer(timeout, lambda: s.interrupt())
    timer.start()
    t = time.time()
    res = s.solve_limited(expect_interrupt=True)
    timer.cancel()
    model = s.get_model() if res else None
    s.delete()
    return res, model, time.time() - t


def twograph(p, C, timeout):
    L = lines_prime(p)
    N = p * p + p + 1
    var = lambda i: i + 1

    def build(pool):
        cls = []
        for ln in L:
            lits = [var(i) for i in ln]
            cls.append(lits)  # >= 1
            cls += CardEnc.atmost(lits, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
        for c in range(p):  # vertical affine part: 1..2 points
            lits = [var(c * p + y) for y in range(p)]
            cls.append(lits)
            cls += CardEnc.atmost(lits, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses
        # symmetry breaking (affine maps fixing the vertical class): S contains (0,0)
        cls.append([var(0)])
        return cls
    res, model, dt = solve(build, N, timeout)
    S = [i for i in range(N) if model and model[i] > 0] if res else None
    return res, S, dt


def subsetB(r, C, timeout):
    sys.path.insert(0, ".")
    from gf import GF
    from constructions import constrB
    F = GF(2, r)
    q = F.q
    aff, inf, vert = constrB(F)
    aff = sorted(set(aff))
    idx = {pt: k for k, pt in enumerate(aff)}
    vinf = len(aff)  # (0:1:0)
    nv = len(aff) + 1
    L = []
    for m in range(q):
        for b in range(q):
            L.append([idx[(x, int(F.ADD[F.MUL[m, x], b]))] for x in range(q) if (x, int(F.ADD[F.MUL[m, x], b])) in idx])
    for c in range(q):
        L.append([k for (x, y), k in idx.items() if x == c] + [vinf])
    L.append([vinf])

    def build(pool):
        cls = []
        for ln in L:
            lits = [k + 1 for k in ln]
            cls.append(lits)
            if len(lits) > C:
                cls += CardEnc.atmost(lits, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
        return cls
    res, model, dt = solve(build, nv, timeout)
    return res, (sum(1 for i in range(nv) if model[i] > 0) if res else None), dt


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "fixedf":
        import fixedf
        sys.argv = [sys.argv[0]] + sys.argv[2:]
        fixedf.main()
        sys.exit(0)
    a, C, T = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    if mode == "twograph":
        res, S, dt = twograph(a, C, T)
        print(f"twograph p={a} C={C}: {'SAT size=%d' % len(S) if res else ('UNSAT' if res is False else 'TIMEOUT')} ({dt:.1f}s)")
        if S:
            print("  S =", S)
    else:
        res, sz, dt = subsetB(a, C, T)
        print(f"subsetB q=2^{a} C={C}: {'SAT size=%s' % sz if res else ('UNSAT' if res is False else 'TIMEOUT')} ({dt:.1f}s)")
