"""Exact small-plane test of the squared-multiplicity mechanism behind square_cost.md (2) and upper_repair.md (4)
(external notes, research/alteration, bf806bc), in its cleanest finite case (t = 2, no auxiliary polynomial):

  p prime, S a point set of PG(2,p) with at most p-1 points per line (the search only forbids full lines: weaker
  hypothesis, stronger test), weights w in {1,2} on S, n = sum of weights, s = |S|,
  every line of total weight >= 2.  Then  n >= 3p  or  n + s >= 5p + 1.

(Derivation in memo sec. 2.5: one non-invariant quadratic factor of base degree j gives
 5j - 2 >= sum a^2 >= 3(2p + j) - 2s and n - 2p >= j.)  Search for a violation at p = 5, split by s:
 s = 9..12 (a blocking set has s >= 9; s >= 13 forces n + s >= 26), n <= min(14, 25 - s).
 Symmetry breaking (sound, PGL(3,5) is 2-transitive on points): (0,0,1) in S, (1,0,0) not in S.
Usage: python3 -B sat_weighted.py s [budget] [slack] [p] >> ../out/sat_weighted.txt   (p = 7: s = 12..17)"""
import sys, time
import sat_extra_lib as L
from sat_extra_lib import PG, IDPool, CardEnc, EncType, Solver
p = int(sys.argv[4]) if len(sys.argv) > 4 else 5; s = int(sys.argv[1]); budget = int(sys.argv[2]) if len(sys.argv) > 2 else 6000000
G = PG(p); N = G.N; pool = IDPool(start_from=2 * N + 1)
x = list(range(1, N + 1)); d = list(range(N + 1, 2 * N + 1))
cls = [[-d[i], x[i]] for i in range(N)]
for l in range(N):
    pts = [int(i) for i in G.Lpts[l]]
    cls.append([-x[i] for i in pts])                                   # no full line
    cls += CardEnc.atleast([x[i] for i in pts] + [d[i] for i in pts], 2, vpool=pool, encoding=EncType.seqcounter).clauses
cls += CardEnc.equals(x, s, vpool=pool, encoding=EncType.seqcounter).clauses
slack = int(sys.argv[3]) if len(sys.argv) > 3 else 0      # slack = 1: is n + s = 5p + 1 attained?
nmax = min(3 * p - 1, 5 * p - s + slack)
cls += CardEnc.atmost(d, nmax - s, vpool=pool, encoding=EncType.seqcounter).clauses
cls += [[x[G.idx[(0, 0, 1)]]], [-x[G.idx[(1, 0, 0)]]]]
t0 = time.time()
with Solver(name='cd15', bootstrap_with=cls) as sol:
    sol.conf_budget(budget); r = sol.solve_limited()
    print(f"p={p}, s={s}: weighted double cover, no full line, n <= {nmax} (n <= 3p-1, n+s <= 5p+{slack}): "
          f"{('SAT (VIOLATION)' if not slack else 'SAT (bound attained)') if r else ('UNSAT' if r is False else 'UNKNOWN')} [{time.time()-t0:.0f}s]", flush=True)
    if r:
        m = sol.get_model(); print("   S =", [i for i in range(N) if m[i] > 0], " doubled =", [i for i in range(N) if m[N + i] > 0])
