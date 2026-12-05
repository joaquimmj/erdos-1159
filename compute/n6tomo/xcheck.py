#!/usr/bin/env python3
"""Cross-check tomo.py (pysat CNF + CaDiCaL) against tomos (C search) on every instance for given p, K,
and check every SAT model of either side with a plain checker. usage: xcheck.py p K tomos_output [limit]"""
import sys
from pysat.solvers import Cadical153
sys.path.insert(0, __import__('os').path.dirname(__file__))
from tomo import instances, cnf, lines_of
p, K = int(sys.argv[1]), int(sys.argv[2]); lim = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
srch = {}
for ln in open(sys.argv[3]):
    f = ln.split(); A = None
    if f[1] == 'SAT': A = {tuple(map(int, x.split(','))) for x in f[3][2:].split(';') if x}
    srch[f[0]] = (f[1], A)
def check(Q, T, A):
    if not all(q in A for q in Q): return False
    for d in T:
        for L in lines_of(p, d):
            if len(A & set(L)) != (4 if any(q in L for q in Q) else 1): return False
    return True
stat = {}
for n, Q, T in instances(p, K)[:lim]:
    top, cl = cnf(p, Q, T); s = Cadical153(bootstrap_with=cl); r = s.solve()
    v = 'SAT' if r else 'UNSAT'
    assert srch[n][0] == v, (n, v, srch[n][0])
    if r:
        A = {(x // p, x % p) for x in [y - 1 for y in s.get_model()[:p * p] if y > 0]}
        assert check(Q, T, A), n
        assert check(Q, T, srch[n][1]), n
    stat[v] = stat.get(v, 0) + 1
print(f'p={p} K={K}: verdicts agree on {sum(stat.values())} instances {stat}; all SAT models checked')
