"""Find (1..4)-sets (every line meets S in 1..4 points) of each size in PG(2,q) with a SAT solver,
then reduce each to a minimal blocking set (removing points keeps the cap).  Output: sets/q{q}.txt"""
import sys, random, os
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
from plane import pg2

def find(q, s, nsol, seed, timeout_conf=200000):
    pts, lines, _ = pg2(q)
    n = len(pts)
    pool = IDPool(start_from=n+1)
    cnf = CNF()
    for L in lines:
        cnf.append([i+1 for i in L])
        cnf.extend(CardEnc.atmost([i+1 for i in L], bound=4, vpool=pool, encoding=EncType.seqcounter).clauses)
    cnf.extend(CardEnc.equals(list(range(1, n+1)), bound=s, vpool=pool, encoding=EncType.totalizer).clauses)
    # weak symmetry breaking: point 0 = (0,0,1) in S  (PGL is transitive on points)
    cnf.append([1])
    sols = []
    rnd = random.Random(seed)
    with Cadical153(bootstrap_with=cnf.clauses) as S:
        for k in range(nsol):
            S.conf_budget(timeout_conf)
            ok = S.solve_limited()
            if not ok: break
            m = S.get_model()
            sol = sorted(i for i in range(n) if m[i] > 0)
            sols.append(sol)
            S.add_clause([-(i+1) for i in sol])   # block this exact set
    return sols

def minimalise(q, sol, rnd):
    pts, lines, ptlines = pg2(q)
    S = set(sol)
    load = [sum(1 for i in L if i in S) for L in lines]
    order = list(S); rnd.shuffle(order)
    for i in order:
        if all(load[j] >= 2 for j in ptlines[i]):
            S.remove(i)
            for j in ptlines[i]: load[j] -= 1
    return sorted(S)

if __name__ == '__main__':
    q = int(sys.argv[1]); smin, smax = int(sys.argv[2]), int(sys.argv[3]); nsol = int(sys.argv[4])
    rnd = random.Random(1)
    os.makedirs('../sets', exist_ok=True)
    out = open(f'../sets/q{q}.txt', 'a')
    for s in range(smin, smax+1):
        sols = find(q, s, nsol, s)
        print(q, s, "found", len(sols), flush=True)
        for sol in sols:
            out.write("S %d %s\n" % (len(sol), " ".join(map(str, sol))))
            mn = minimalise(q, sol, rnd)
            if len(mn) < len(sol):
                out.write("M %d %s\n" % (len(mn), " ".join(map(str, mn))))
    out.close()
