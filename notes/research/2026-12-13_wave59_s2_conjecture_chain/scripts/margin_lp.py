"""xi*(C) = inf over mu in [1, C] of the least mass at 0 of a law on {0..C} whose factorial moments of
orders 1..j0(C) are exactly mu, mu^2, ..., mu^j0.  (Numerical LP on a mu grid; illustrates the
compactness constant xi(C) of Lemma R2 in the memo; not used in any proof.)"""
import numpy as np
from scipy.optimize import linprog

J0 = {4: 4, 5: 4, 6: 4, 7: 4, 8: 6, 9: 6, 10: 6, 11: 6, 12: 8}


def ff(x, i):
    v = 1.0
    for k in range(i):
        v *= (x - k)
    return v


def min_p0(C, j, mu):
    xs = np.arange(0, C + 1)
    A = [np.ones(C + 1)]
    b = [1.0]
    for i in range(1, j + 1):
        A.append(np.array([ff(x, i) for x in xs]) / mu ** i)
        b.append(1.0)
    c = np.zeros(C + 1)
    c[0] = 1.0
    r = linprog(c, A_eq=np.array(A), b_eq=np.array(b), bounds=[(0, None)] * (C + 1), method="highs")
    return r.fun if r.status == 0 else None


if __name__ == "__main__":
    for C in range(4, 13):
        j = J0[C]
        best = (2.0, None)
        infeas = 0
        for mu in np.linspace(1.0, C, 600):
            v = min_p0(C, j, mu)
            if v is None:
                infeas += 1
                continue
            if v < best[0]:
                best = (v, mu)
        print(f"C={C} j0={j} xi*~{best[0]:.4g} at mu={best[1]}  (grid points with no law on 0..C at all: {infeas}/600)")
