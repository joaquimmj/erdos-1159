"""SAT search for f: F_p -> F_p with cap <= C (every non-vertical line meets the graph in <= C points)
and f(x) - m x a permutation for every m in D.  Usage:
  python3 dlt_sat.py p C k Dmode timeout [seed]
Dmode: 'int' D = {0..k-1}; 'rand' D = {0} + random; 'free' only |D| >= k required (D chosen by the solver,
via indicator variables).  Symmetry: affine normalisation lets 0 in D and f(0) = 0.
Prints SAT/UNSAT/TIMEOUT and on SAT the function with re-checked cap and bijective-slope count."""
import sys, time, threading, random
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def check(f, p):
    cap, bij = 0, []
    for m in range(p):
        cnt = [0]*p
        for x in range(p):
            cnt[(f[x]-m*x) % p] += 1
        cap = max(cap, max(cnt))
        if max(cnt) == 1:
            bij.append(m)
    return cap, bij

def run(p, C, k, mode, timeout, seed=1):
    pool = IDPool()
    v = lambda x, y: pool.id(('v', x, y))
    cls = []
    for x in range(p):
        lits = [v(x, y) for y in range(p)]
        cls += CardEnc.equals(lits, 1, vpool=pool, encoding=EncType.seqcounter).clauses
    cls.append([v(0, 0)])
    rng = random.Random(seed)
    if mode == 'int':
        D = list(range(k))
    elif mode == 'rand':
        D = [0] + rng.sample(range(1, p), k-1)
    else:
        D = None
    for m in range(p):
        ind = pool.id(('d', m)) if D is None else None
        for b in range(p):
            lits = [v(x, (m*x+b) % p) for x in range(p)]
            if D is not None and m in D:
                cls += CardEnc.equals(lits, 1, vpool=pool, encoding=EncType.seqcounter).clauses
            else:
                cls += CardEnc.atmost(lits, C, vpool=pool, encoding=EncType.seqcounter).clauses
                if D is None:
                    # ind -> at most 1 on this line (then exactly one since p points over p lines)
                    am1 = CardEnc.atmost(lits, 1, vpool=pool, encoding=EncType.pairwise).clauses
                    cls += [[-ind] + c for c in am1]
    if D is None:
        cls.append([pool.id(('d', 0))])
        if k >= 2:
            cls.append([pool.id(('d', 1))])  # AGL(1,p) acts 2-transitively on slopes
        inds = [pool.id(('d', m)) for m in range(p)]
        cls += CardEnc.atleast(inds, k, vpool=pool, encoding=EncType.seqcounter).clauses
    s = Solver(name='cadical195', bootstrap_with=cls)
    # CaDiCaL in pysat cannot be interrupted: run the whole script under an outer `timeout`
    t = time.time(); res = s.solve()
    dt = time.time() - t
    if res:
        mdl = set(l for l in s.get_model() if l > 0)
        f = [next(y for y in range(p) if v(x, y) in mdl) for x in range(p)]
        cap, bij = check(f, p)
        print(f"p={p} C={C} k={k} D={mode}: SAT ({dt:.1f}s) cap={cap} #bij={len(bij)} bij={bij} f={f}", flush=True)
    else:
        print(f"p={p} C={C} k={k} D={mode}: {'UNSAT' if res is False else 'TIMEOUT'} ({dt:.1f}s)", flush=True)
    return res

if __name__ == '__main__':
    a = sys.argv
    run(int(a[1]), int(a[2]), int(a[3]), a[4], float(a[5]), int(a[6]) if len(a) > 6 else 1)
