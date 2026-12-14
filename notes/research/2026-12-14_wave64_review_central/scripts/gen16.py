"""Attempt: one (1..4)-set of PG(2,16) of size s (class C sizes are s = 2 mod 3), CaDiCaL with a wall-clock limit.
Usage: python3 -B gen16.py s seconds  -> ../out/q16_s{s}.json (if found)"""
import sys, json, random, threading
W63 = '/home/user/erdos-1159/notes/research/2026-12-14_wave63_review_conic/scripts'
sys.path.insert(0, W63)
from plane import PG
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
s = int(sys.argv[1]); T = float(sys.argv[2]); random.seed(s)
G = PG(16); N = G.N
pool = IDPool(start_from=N + 1); cls = []
for l in range(N):
    lits = [int(i) + 1 for i in G.Lpts[l]]
    cls.append(lits)
    cls += CardEnc.atmost(lits, 4, vpool=pool, encoding=EncType.seqcounter).clauses
cls += CardEnc.equals(list(range(1, N + 1)), s, vpool=pool, encoding=EncType.seqcounter).clauses
with Solver(name='cd15', bootstrap_with=cls) as sol:
    sol.set_phases([v if random.random() < s / N else -v for v in range(1, N + 1)])
    sol.conf_budget(int(T * 20000))
    r = sol.solve_limited()
    print('s', s, 'result', r, flush=True)
    if r:
        S = [v - 1 for v in sol.get_model()[:N] if v > 0]
        json.dump(S, open(f'../out/q16_s{s}.json', 'w'))
