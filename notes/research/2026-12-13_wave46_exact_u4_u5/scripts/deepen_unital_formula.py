"""deepen_unital_formula.py -- exact ||f||_{U^d} for the Hermitian unital dual load via the
quadratic-cube formula of deepen.md, Prop. 5.2:

  f = 1 - Q*1[phi = 0],  phi(m,b) = N(m) + Tr(b) in F_Q  (F_p-quadratic map G -> F_Q),
  ||f||_{U^d}^{2^d} = E_{beta} E_{z,a} prod_omega F(z + omega.a + sum_{i<j} omega_i omega_j beta_ij),
  F(v) = Q*1[v=0] - 1,  beta_ij = B(k_i,k_j) = Tr_{Q^2/Q}(k_i^Q k_j), k_i uniform in F_{Q^2}.

Q prime.  F_{Q^2} = F_Q[theta]/(theta^2 - n), n a non-square; B(x,y) = 2(x0 y0 - n x1 y1).
usage: python3 deepen_unital_formula.py
"""
import itertools
import numpy as np


def nonsquare(Q):
    sq = {(x * x) % Q for x in range(1, Q)}
    return next(x for x in range(2, Q) if x not in sq)


def beta_distribution(Q, d):
    n = nonsquare(Q)
    pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
    # enumerate k in (F_Q^2)^d
    grids = np.indices((Q,) * (2 * d), dtype=np.int16).reshape(2 * d, -1).astype(np.int32)
    k0 = grids[0::2]; k1 = grids[1::2]
    code = np.zeros(grids.shape[1], dtype=np.int64)
    for (i, j) in pairs:
        bij = (2 * (k0[i] * k0[j] - n * k1[i] * k1[j])) % Q
        code = code * Q + bij
    cnt = np.bincount(code, minlength=Q ** len(pairs))
    return pairs, cnt / cnt.sum()


def norm(Q, d):
    pairs, P = beta_distribution(Q, d)
    omegas = list(itertools.product((0, 1), repeat=d))
    za = np.array(list(itertools.product(range(Q), repeat=d + 1)), dtype=np.int64)  # (z,a)
    lin = np.array([za[:, 0] + sum(w[i] * za[:, i + 1] for i in range(d)) for w in omegas])  # (2^d, Q^{d+1})
    tot = 0.0
    idx = np.nonzero(P)[0]
    for c in idx:
        # decode beta
        beta = []
        cc = int(c)
        for _ in pairs:
            beta.append(cc % Q); cc //= Q
        beta = beta[::-1]
        quad = np.array([sum(w[i] * w[j] * b for (i, j), b in zip(pairs, beta)) for w in omegas])
        vals = (lin + quad[:, None]) % Q
        Fv = np.where(vals == 0, Q - 1.0, -1.0)
        tot += P[c] * float(np.mean(np.prod(Fv, axis=0)))
    return tot


if __name__ == "__main__":
    print("Q  d  ||f||^{2^d}   v=Q-1   N_d/|G| = rho^{2^d}   rho_d   ||f||_{U^d}")
    for d, Qs in ((3, (3, 5, 7, 11, 13)), (4, (3, 5)), (5, (3,))):
        for Q in Qs:
            val = norm(Q, d)
            v = Q - 1.0
            r = val / v ** (2 ** (d - 1))
            print(f"{Q:2d} {d}  {val:.8g}  {v:.0f}  {r:.6g}  {r ** (1 / 2 ** d):.4f}  {val ** (1 / 2 ** d):.4f}", flush=True)
