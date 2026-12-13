"""For a single class profile L (values in {0..C} if the orbit is a C-arc): least j such that no law on {0..C}
has factorial moments within relative slack delta of the Poisson(lam) values lam^i, i = 1..j.
Exact feasibility LP (scipy HiGHS), lam on a grid."""
import numpy as np, math
from scipy.optimize import linprog

def feasible(C, lam, j, delta):
    xs = np.arange(C + 1)
    A_eq = [np.ones(C + 1)]; b_eq = [1.0]
    A_ub, b_ub = [], []
    for i in range(1, j + 1):
        row = np.array([math.perm(x, i) if x >= i else 0 for x in xs], float)
        t = lam ** i
        A_ub.append(row); b_ub.append(t * (1 + delta))
        A_ub.append(-row); b_ub.append(-t * (1 - delta))
    r = linprog(np.zeros(C + 1), A_ub=np.array(A_ub), b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq,
                bounds=[(0, None)] * (C + 1), method='highs')
    return r.status == 0

print('# C delta | least j (per lam) making {0..C}-laws infeasible; lam grid')
for delta in (0.0, 0.02):
    for C in range(3, 11):
        grid = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0]
        grid = [l for l in grid if l <= C]
        res = []
        for lam in grid:
            j = 1
            while j <= C + 1 and feasible(C, lam, j, delta):
                j += 1
            res.append((lam, j))
        print(C, delta, ' '.join('%g:%d' % t for t in res))
