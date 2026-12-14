"""Which one-sided patterns of factorial-moment bounds exclude laws on {1..C}?

Constraints: m_1 = mu, m_2 = mu^2 (both hold for every set, invariant or not), and for each j in the
pattern either m_j >= (1-eta) mu^j ('>') or m_j <= (1+eta) mu^j ('<').  We report the largest eta for
which the system is infeasible for every mu in [1, C] (grid step 2e-3, floating LP: numerical scan).
'>' bounds survive planting (planting only raises M_j); '<' bounds are what planting breaks.
"""
import itertools, numpy as np
from scipy.optimize import linprog

def falling(k, j):
    r = 1
    for i in range(j): r *= (k - i)
    return r

def feasible(C, mu, pat, eta):
    ks = np.arange(1, C + 1)
    A_eq = [np.ones(C), ks.astype(float), np.array([falling(k, 2) for k in ks], float)]
    b_eq = [1, mu, mu * mu]
    A_ub, b_ub = [], []
    for j, sg in pat:
        row = np.array([falling(k, j) for k in ks], float)
        if sg == '>': A_ub.append(-row); b_ub.append(-(1 - eta) * mu ** j)
        else:         A_ub.append(row);  b_ub.append((1 + eta) * mu ** j)
    res = linprog(np.zeros(C), A_ub=np.array(A_ub) if A_ub else None, b_ub=b_ub if b_ub else None,
                  A_eq=np.array(A_eq), b_eq=b_eq, bounds=[(0, None)] * C, method='highs')
    return res.status == 0

def margin(C, pat, grid):
    # largest eta in {0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.001, 0} with infeasibility on the whole grid
    for eta in (0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.001, 0.0):
        if not any(feasible(C, mu, pat, eta) for mu in grid):
            return eta
    return None

if __name__ == '__main__':
    print("C  pattern                      margin eta (None = some law survives even at eta=0)")
    for C in range(4, 9):
        grid = np.arange(1.0, C + 1e-9, 2e-3)
        Jmax = 4 if C <= 7 else 6
        js = list(range(3, Jmax + 1))
        for signs in itertools.product('<>-', repeat=len(js)):
            pat = [(j, s) for j, s in zip(js, signs) if s != '-']
            if not pat: continue
            mg = margin(C, pat, grid)
            if mg is not None or C <= 7:
                print(f"{C:2d} {' '.join(f'M{j}{s}' for j, s in pat):28s} {mg}", flush=True)
