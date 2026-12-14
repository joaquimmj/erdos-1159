"""Discrete phase space of F_q^2 (q odd): Wootters / Gibbons-Hoffman-Wootters phase-point operators
<x|A_(a,b)|y> = [x+y = 2a] psi(Tr(b(x-y))),  psi(t) = exp(2 pi i t / p),
and the operator rho_S = (1/s) sum_{u in S_aff} A_u of an affine point set S_aff (boolean q x q array A[a,b])."""
import os
import numpy as np
from gfq import GF

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


def psi_table(F):
    w = np.exp(2j * np.pi / F.p)
    return w ** F.tr[F.mul]          # Psi[b, d] = psi(Tr(b d))


def rho(F, A, Psi=None):
    q = F.q
    if Psi is None:
        Psi = psi_table(F)
    Fib = A.astype(float) @ Psi          # Fib[a, d] = sum_{b in S_a} psi(Tr(b d))  (Fourier transform of the vertical fibre)
    xs = np.arange(q)
    a = F.mul[F.add[xs[:, None], xs[None, :]], F.half]
    d = F.add[xs[:, None], F.neg[xs][None, :]]
    return Fib[a, d] / A.sum()


def A_op(F, u, Psi):
    q = F.q
    a, b = u
    M = np.zeros((q, q), complex)
    for x in range(q):
        y = F.add[F.add[a, a], F.neg[x]]
        M[x, y] = Psi[b, F.add[x, F.neg[y]]]
    return M


def wigner(F, R, Psi):
    """W(a,b) = (1/q) Tr(R A_(a,b))."""
    q = F.q
    W = np.zeros((q, q))
    xs = np.arange(q)
    for a in range(q):
        ys = F.add[F.add[a, a], F.neg[xs]]
        g = R[xs, ys]                       # R[x, 2a-x]
        dd = F.add[ys, F.neg[xs]]           # A[y,x] = psi(Tr(b (y-x)))
        W[a] = np.real(Psi[:, dd] @ g) / q
    return W


def read_triples(path):
    T = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        T.append(tuple(map(int, line.split()[:3])))
    return T


def from_homog(F, T):
    q = F.q
    A = np.zeros((q, q), dtype=bool)
    I = np.zeros(q + 1, dtype=bool)
    for a, b, c in T:
        a, b, c = a % q, b % q, c % q
        if c:
            ci = F.inv[c]
            A[F.mul[a, ci], F.mul[b, ci]] = True
        elif a:
            I[F.mul[b, F.inv[a]]] = True
        else:
            I[q] = True
    return A, I


def affine_loads(F, A):
    """(q+1) x q array: loads of affine lines y = m x + c (rows m < q) and x = c (row q)."""
    q = F.q
    xs = np.arange(q)
    out = np.zeros((q + 1, q), dtype=np.int64)
    for m in range(q):
        Y = F.add[F.mul[m, xs][:, None], xs[None, :]]
        out[m] = A[xs[:, None], Y].sum(0)
    out[q] = A.sum(1)
    return out


def proj_loads(F, A, I):
    cls = affine_loads(F, A) + I[:, None]
    return np.concatenate([cls.ravel(), [I.sum()]])


def tracenorm(R):
    ev = np.linalg.eigvalsh(R)
    return np.abs(ev).sum(), ev


def energy(F, A):
    """additive energy E(S) = #{u+w = v+z} of S_aff in (F_q^2,+) via FFT on F_p^{2r}."""
    p, r, q = F.p, F.r, F.q
    arr = np.zeros((p,) * (2 * r))
    for x, y in zip(*np.nonzero(A)):
        arr[tuple(F.digs[x]) + tuple(F.digs[y])] = 1
    G = np.abs(np.fft.fftn(arr)) ** 2
    return float((G ** 2).sum() / q ** 2)


def random_like(rng, q, s):
    B = np.zeros(q * q, dtype=bool)
    B[rng.choice(q * q, s, replace=False)] = True
    return B.reshape(q, q)


RMT = 8 / (3 * np.pi)   # semicircle: E|lambda| = 4R/(3 pi), R = 2/sqrt(s)  =>  ||rho||_1 ~ (8/3pi) q / sqrt(s)
