"""deepen_phasecheck.py -- check the analytic constants of Theorem B on single phases
g(m,b) = 1_A(m) psi(Tr(M(m) b)) by exact FFT Gowers norms (deepen.md Section 3.5).

  trace triple: M(m) = c m^{-2}, q = 2^r          Theorem B: ||g||_{U^3}^8 <= 7/q^2,  ||g||_{U^2}^4 <= 1/q^2
  S_A, Q = 5:  M(m)^4 m^5 = nu_j on A_j, q = 5^r  Theorem B: ||g||_{U^3}^8 <= 73/q^2, ||g||_{U^2}^4 <= 1/q^2
usage: python3 deepen_phasecheck.py
"""
import itertools
import numpy as np
from deepen_families import GF


def to_grid(F, h):
    p, k = F.p, F.k
    arr = np.zeros((p,) * (2 * k), dtype=complex)
    for m in range(F.q):
        dm = tuple(F.digits[m])
        for b in range(F.q):
            arr[dm + tuple(F.digits[b])] = h[m, b]
    return arr


def gowers_c(f, d):
    ax = tuple(range(f.ndim))
    def u2(g):
        return float(np.sum(np.abs(np.fft.fftn(g) / g.size) ** 4))
    if d == 2:
        return u2(f)
    tot = 0.0
    for h in itertools.product(*[range(s) for s in f.shape]):
        tot += u2(np.roll(f, h, axis=ax) * np.conj(f))
    return tot / f.size


def trace(F, x):
    t, y = 0, x
    for _ in range(F.k):
        t = F.add[t, y]
        y = F.pw(y, F.p)
    return int(t)


def phase_grid(F, Mvals):
    q, p = F.q, F.p
    tr = np.array([trace(F, x) for x in range(q)])
    g = np.zeros((q, q), dtype=complex)
    for m in range(q):
        if Mvals[m] is None:
            continue
        for b in range(q):
            g[m, b] = np.exp(2j * np.pi * tr[F.mul[Mvals[m], b]] / p)
    return g


if __name__ == "__main__":
    for r in (4, 5, 6):
        F = GF(2, r)
        c = F.alog[1]
        Mv = [None] + [int(F.mul[c, F.pw(m, F.q - 3)]) for m in range(1, F.q)]   # c m^{-2}
        G = to_grid(F, phase_grid(F, Mv))
        u2, u3 = gowers_c(G, 2), gowers_c(G, 3)
        print(f"trace-triple phase q={F.q:4d}: q^2*||g||_U2^4={u2 * F.q**2:.4f} (Thm B <= 1)   "
              f"q^2*||g||_U3^8={u3 * F.q**2:.4f} (Thm B <= 7)", flush=True)
    for r in (2, 3):
        F = GF(5, r)
        q, Q = F.q, 5
        powers = {F.pw(x, Q - 1) for x in range(1, q)}
        nu = next(x for x in range(1, q) if x not in powers)
        for j, nuj in enumerate((1, nu)):
            Mv = [None] * q
            for m in range(1, q):
                target = F.mul[nuj, F.pw(F.pw(m, Q), q - 2)]          # nu_j / m^Q
                for beta in range(1, q):
                    if F.pw(beta, Q - 1) == target:
                        Mv[m] = beta; break
            G = to_grid(F, phase_grid(F, Mv))
            u2, u3 = gowers_c(G, 2), gowers_c(G, 3)
            print(f"S_A(Q=5) phase j={j} q={q:4d}: |A|={sum(v is not None for v in Mv)}  "
                  f"q^2*||g||_U2^4={u2 * q**2:.4f} (<= 1)  q^2*||g||_U3^8={u3 * q**2:.4f} (Thm B <= 73)", flush=True)
