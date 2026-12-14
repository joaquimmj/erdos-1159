"""Upper bound for V*(q), q prime: find (1..4)-sets of PG(2,q) (every line meets S in 1..4 points) by SAT for each
size s in a range (several random seeds = random assumptions), and for every point O compute the pencil profile
(sigma, a1..a4) and V = sum_k a_k (k - mu)^2, mu = (sum_k k a_k)/(q+1) (W45-vstar definition).  Report the
minimum V found.  Loads are recounted with plain integer arithmetic.  usage: vstar_upper.py q smin smax seeds"""
import random, sys
from fractions import Fraction as Fr
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from pysat.solvers import Cadical195
q, smin, smax, seeds = map(int, sys.argv[1:5])
pts = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
lines = pts[:]                      # dual coordinates
inc = [[i for i, P in enumerate(pts) if sum(a * b for a, b in zip(P, L)) % q == 0] for L in lines]
N = len(pts)
best = None
for s in range(smin, smax + 1):
    cnf = CNF(); top = N
    for Lp in inc:
        lits = [i + 1 for i in Lp]
        cnf.extend([lits])                                        # at least 1
        e = CardEnc.atmost(lits, bound=4, top_id=top, encoding=EncType.seqcounter); top = max(top, e.nv); cnf.extend(e.clauses)
    e = CardEnc.equals(list(range(1, N + 1)), bound=s, top_id=top, encoding=EncType.seqcounter); cnf.extend(e.clauses)
    for sd in range(seeds):
        rnd = random.Random(1000 * s + sd)
        assum = [v if rnd.random() < s / N else -v for v in rnd.sample(range(1, N + 1), 12)]
        with Cadical195(bootstrap_with=cnf.clauses) as sol:
            if not sol.solve(assumptions=assum):
                continue
            m = set(v - 1 for v in sol.get_model()[:N] if v > 0)
        loads = [len(m.intersection(Lp)) for Lp in inc]
        assert len(m) == s and min(loads) >= 1 and max(loads) <= 4
        for o in range(N):
            a = [0] * 4
            for j, Lp in enumerate(inc):
                if o in Lp:
                    a[loads[j] - 1] += 1
            mu = Fr(sum((k + 1) * a[k] for k in range(4)), q + 1)
            V = sum(a[k] * (k + 1 - mu) ** 2 for k in range(4))
            rec = (V, s, int(o in m), tuple(a))
            if best is None or rec < best:
                best = rec
        print(f"s={s} seed={sd}: running min (V, s, sigma, a) = {best[0]} {best[1:]}", flush=True)
print("minimum V found:", best[0], "profile (s, sigma, a) =", best[1:])
