"""Exploration: integer level-1 (MILP) with k-types restricted to U."""
import sys, itertools
from explore1 import *
from scipy.optimize import milp, LinearConstraint, Bounds
def ipfeas(s, t, k, U):
    V, nA, M, r, g = system(s, t, k, U)
    M = np.array(M, float); r = np.array(r, float)
    res = milp(np.zeros(len(V)), constraints=[LinearConstraint(M, r, r), LinearConstraint(np.array([g], float), 1, np.inf)], integrality=np.ones(len(V)), bounds=Bounds(0, np.inf), options={'time_limit': 600})
    return res.status
if __name__ == '__main__':
    k, s = int(sys.argv[1]), int(sys.argv[2])
    T = p0types(k, s)
    for t in [t for t in I.tvecs(s) if 4*t[3] <= k*s]:
        if not lpfeas(s, t, k, set(T)): continue
        out = []
        for r_ in range(1, len(T)+1):
            for u in itertools.combinations(T, r_):
                if any(set(w) <= set(u) for w in out): continue
                st = ipfeas(s, t, k, set(u))
                if st != 2: out.append(u if st == 0 else ('?',)+u)
        print(k, s, 't4', t[3], 'minimal IP-feasible U:', out, flush=True)
