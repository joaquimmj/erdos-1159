import sys
from pysat.formula import CNF
from pysat.solvers import Solver
pl=CNF(from_file=sys.argv[1]); ab=CNF(from_file=sys.argv[2]); n=int(sys.argv[3])
def models(f):
    out=set()
    with Solver(name='cd19',bootstrap_with=f.clauses) as s:
        while s.solve():
            m=s.get_model()[:n]; out.add(tuple(m)); s.add_clause([-l for l in m])
            if len(out)>5000: break
    return out
mp=models(pl); ma=models(ab)
print(len(mp),len(ma), mp==ma)
