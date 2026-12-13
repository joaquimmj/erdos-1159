"""How loose is the order-J moment relaxation A_J(C)?  (asymptotic laws, m1 = K, m2 = K^2)
For each K in the (1..C) window: maximise the mass P(X=0) (skew lines) and P(X >= C+1) of a law X on {0..M}
whose factorial moments m_3..m_J coincide with those of SOME law on {1..C} with the same K.
LP in the joint variables (law on {0..M}, law on {1..C})."""
import numpy as np
from scipy.optimize import linprog
import measure

M = 30


def lp(C, K, J, which):
    xs = np.arange(0, M + 1, dtype=float)
    ys = np.arange(1, C + 1, dtype=float)
    nx, ny = len(xs), len(ys)
    Aeq, beq = [], []
    Aeq.append(np.concatenate([np.ones(nx), np.zeros(ny)])); beq.append(1)
    Aeq.append(np.concatenate([np.zeros(nx), np.ones(ny)])); beq.append(1)
    for j in (1, 2):
        Aeq.append(np.concatenate([measure.ff(xs, j), np.zeros(ny)])); beq.append(K ** j)
        Aeq.append(np.concatenate([np.zeros(nx), measure.ff(ys, j)])); beq.append(K ** j)
    for j in range(3, J + 1):
        Aeq.append(np.concatenate([measure.ff(xs, j) / K ** j, -measure.ff(ys, j) / K ** j])); beq.append(0)
    c = np.zeros(nx + ny)
    if which == "zero":
        c[0] = -1
    else:
        c[C + 1:nx] = -1
    r = linprog(c, A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * (nx + ny), method="highs")
    return -r.fun if r.status == 0 else None


if __name__ == "__main__":
    print("C J  max_K P(0)  [argmax K]   max_K P(>=C+1)   (laws on {0..%d}; K grid in the (1..C) window)" % M)
    for C in (4, 5, 6, 7, 8):
        for J in (4, 6, 8):
            if J > 2 * C:
                continue
            best0, bestK, bestO = 0, None, 0
            for K in np.linspace(1.02, C - 0.02, 240):
                a = lp(C, K, J, "zero")
                if a is None:
                    continue
                if a > best0:
                    best0, bestK = a, K
                b = lp(C, K, J, "over")
                bestO = max(bestO, b)
            print(C, J, "%.4f [K=%.2f]" % (best0, bestK if bestK else -1), "%.4f" % bestO, flush=True)
