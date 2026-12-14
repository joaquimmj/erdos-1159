r"""Search for cap-C blocking sets in PG(2,2^r) of the 'span(1,x)-fibre' shape found in PG32_c5:

    S = {(0:1:0)} ∪ { (x, y) : x in X, y in a_x + span_F2(1, x) },     X ⊆ F_q \ F_2,

optionally Frobenius-invariant (X^2 = X, a_{x^2} = a_x^2 mod span(1,x^2)).
Vertical lines have load 1 or 5, the line at infinity load 1; an affine line y = m x + b has load
n(m,b) = #{x in X : a_x + m x + b in span(1,x)}.  We ask 1 <= n(m,b) <= C for all (m,b).

usage: python3 shape_search.py r C [frob=1] [timeout_s=300] [seed]
"""
import sys, time, itertools, random
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from pg2 import GF2r


EXTRA = False

def build(r, C, frob=True):
    F = GF2r(r); q = F.q; mul = F.mul
    sq = lambda a, i: F.pw(a, 1 << (i % r))
    elems = list(range(2, q))
    orbit_of, orbits = {}, []
    for x in elems:
        if x in orbit_of: continue
        orb = [x]
        if frob:
            y = mul(x, x)
            while y != x:
                orb.append(y); y = mul(y, y)
        for i, y in enumerate(orb): orbit_of[y] = (len(orbits), i)
        orbits.append(orb)
    def coset(rep, a):
        return min(a, a ^ 1, a ^ rep, a ^ rep ^ 1)
    pool = IDPool()
    allowed = []
    for o, orb in enumerate(orbits):
        rep, d = orb[0], len(orb)
        ks = sorted({coset(rep, a) for a in range(q)})
        if frob:
            ks = [k for k in ks if coset(rep, sq(k, d)) == k]
        allowed.append(set(ks))
    var = lambda o, k: pool.id(("z", o, k))
    cnf = CNF()
    for o in range(len(orbits)):
        lits = [var(o, k) for k in sorted(allowed[o])]
        for c in CardEnc.atmost(lits, 1, vpool=pool, encoding=EncType.pairwise if len(lits) < 9 else EncType.seqcounter).clauses:
            cnf.append(c)
    seen = set()
    nlines = 0
    for m in range(q):
        for b in range(q):
            lits = []
            if EXTRA:
                if b in (0, 1): lits.append(pool.id(("e0",)))
                if (m ^ b) in (0, 1): lits.append(pool.id(("e1",)))
                if m in (0, 1): lits.append(pool.id(("einf",)))
            for x in elems:
                o, i = orbit_of[x]
                rep = orbits[o][0]
                t = mul(m, x) ^ b
                a = sq(t, r - i) if frob else t
                k = coset(rep, a)
                if k in allowed[o]:
                    lits.append(var(o, k))
            key = tuple(sorted(lits))
            if key in seen: continue
            seen.add(key); nlines += 1
            if not lits:
                return None, None, None, F, orbits, allowed
            cnf.append(sorted(set(lits)))
            if len(lits) > C:
                for c in CardEnc.atmost(lits, C, vpool=pool, encoding=EncType.totalizer).clauses:
                    cnf.append(c)
    return cnf, pool, nlines, F, orbits, allowed


def decode(model, pool, F, orbits, allowed, frob=True):
    r = F.r; mul = F.mul
    pos = set(l for l in model if l > 0)
    A = {}
    for o, orb in enumerate(orbits):
        for k in allowed[o]:
            if pool.id(("z", o, k)) in pos:
                for i, x in enumerate(orb):
                    A[x] = F.pw(k, 1 << i) if frob else k
    return A


def realise(F, A):
    """explicit point set in PG(2,q) of pg2.Plane"""
    from pg2 import Plane
    P = Plane(F)
    S = [P.norm(0, 1, 0)]
    for x, a in A.items():
        for e in (0, 1):
            for d in (0, 1):
                S.append(P.aff(x, a ^ e ^ (x if d else 0)))
    return P, S


if __name__ == "__main__":
    r, C = int(sys.argv[1]), int(sys.argv[2])
    assert C >= 5, "vertical lines x in X have load 5 in this shape"
    frob = bool(int(sys.argv[3])) if len(sys.argv) > 3 else True
    EXTRA = len(sys.argv) > 4 and sys.argv[4] == "extra" 
    t0 = time.time()
    cnf, pool, nl, F, orbits, allowed = build(r, C, frob)
    if cnf is None:
        print("r=%d C=%d frob=%d: some line has no possible point -> UNSAT trivially" % (r, C, frob)); sys.exit()
    print("r=%d C=%d frob=%d: %d orbits, %d vars, %d clauses, %d distinct line constraints, build %.1fs" % (
        r, C, frob, len(orbits), pool.top, len(cnf.clauses), nl, time.time() - t0), flush=True)
    with Solver(name="cadical153", bootstrap_with=cnf.clauses) as s:
        ok = s.solve()
        print("result:", "SAT" if ok else "UNSAT", "%.1fs" % (time.time() - t0))
        if ok:
            A = decode(s.get_model(), pool, F, orbits, allowed, frob)
            P, S = realise(F, A)
            if EXTRA:
                pos = set(l for l in s.get_model() if l > 0)
                ex = [n for n in ("e0", "e1", "einf") if pool.id((n,)) in pos]
                print("extras:", ex)
                if "e0" in ex: S += [P.aff(0, 0), P.aff(0, 1)]
                if "e1" in ex: S += [P.aff(1, 0), P.aff(1, 1)]
                if "einf" in ex: S += [P.norm(1, 0, 0), P.norm(1, 1, 0)]
            h = P.hist(S)
            print("|X|=%d |S|=%d hist=%s" % (len(A), len(set(S)), h))
            print("A =", sorted(A.items()))
