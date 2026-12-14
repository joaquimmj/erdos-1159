"""Count all models of the binomial encoding (calibration). usage: count_binom.py p C [x:y1,y2 ...]"""
import sys
from pysat.solvers import Solver
from gencnf_binom import build, parse_fixed
p, C = int(sys.argv[1]), int(sys.argv[2])
nv, cls = build(p, C, parse_fixed(sys.argv[3:]))
n = 0
with Solver(name="cadical153", bootstrap_with=cls) as s:
    while s.solve():
        m = s.get_model()
        n += 1
        s.add_clause([-l for l in m if abs(l) <= nv])
print(p, C, sys.argv[3:], "models", n)
