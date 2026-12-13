"""Minimal separating moment order j0*(C).
For a law nu on {1..C} with factorial moments m_1 = K, m_2 = K^2 (the asymptotic values forced in every
projective plane), ask whether m_j = K^j (Poisson values) is possible for j = 3..J, for some K.
j0*(C) = least J for which this is infeasible for every K on a fine grid (and at the grid ends).
Also prints, for J = 4, whether (u,v) = (1,1) lies inside the asymptotic (1..C) moment polygon, and the
polygon's distance to (1,1) (minimised over K) -- the order-4 margin."""
import numpy as np
from scipy.optimize import linprog
import measure


def ffv(C, j):
    x = np.arange(1, C + 1, dtype=float)
    return measure.ff(x, j)


def feasible(C, K, J, slack=0.0):
    A = [np.ones(C)] + [ffv(C, j) / K ** j for j in range(1, J + 1)]
    b = [1.0] + [1.0] * J
    A = np.array(A)
    if slack == 0:
        r = linprog(np.zeros(C), A_eq=A, b_eq=b, bounds=[(0, None)] * C, method="highs")
        return r.status == 0
    # minimise max deviation t for j>=3 : |A_j nu - 1| <= t
    n = C + 1
    Aeq = np.hstack([A[:3], np.zeros((3, 1))])
    Aub, bub = [], []
    for j in range(3, J + 1):
        Aub.append(np.append(A[j], -1.0)); bub.append(1.0)
        Aub.append(np.append(-A[j], -1.0)); bub.append(-1.0)
    c = np.zeros(n); c[-1] = 1
    r = linprog(c, A_ub=np.array(Aub), b_ub=bub, A_eq=Aeq, b_eq=b[:3], bounds=[(0, None)] * n, method="highs")
    return r.fun if r.status == 0 else None


if __name__ == "__main__":
    print("C  Kwindow        j0*(C)  margin_J4(min over K of max_j|m_j/K^j - 1|, j=3,4)  margin_J(j0*)")
    for C in range(4, 21):
        Ks = []
        for K in np.linspace(1.0001, C - 0.0001, 4000):
            if feasible(C, K, 2):
                Ks.append(K)
        Ks = np.array(Ks)
        j0 = None
        for J in range(3, 2 * C + 1):
            if not any(feasible(C, K, J) for K in Ks):
                j0 = J
                break
        m4 = min(feasible(C, K, 4, slack=1) for K in Ks[::20])
        mj = min(feasible(C, K, j0, slack=1) for K in Ks[::20]) if j0 else None
        print(C, "[%.3f,%.3f]" % (Ks.min(), Ks.max()), j0, "%.4f" % m4, "%.4f" % mj if mj is not None else "-", flush=True)
