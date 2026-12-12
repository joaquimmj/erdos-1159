import sys
from pysat.formula import CNF
from pysat.solvers import Solver
f=CNF(from_file=sys.argv[1]); s=Solver(name=sys.argv[2], bootstrap_with=f.clauses)
r=s.solve(); print('RESULT', r)
if r: print('MODEL', ' '.join(str(x) for x in s.get_model() if x>0))
