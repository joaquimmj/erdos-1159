"""Exact identities of rho_S (Section 2 of the memo), checked numerically:
 (I1) Tr(A_u A_v) = q [u=v], A_u Hermitian unitary, Tr A_u = 1;
 (I2) Wigner function of rho_S equals 1_S/s;
 (I3) P_L = (1/q) sum_{u in L} A_u is a rank-one projector for every affine line L; projectors of distinct
      parallel classes are mutually unbiased (|<e|f>|^2 = 1/q); so <P_L, rho_S> = |S cap L|/s (MUB marginals = loads);
 (I4) Tr rho_S^2 = q/s;
 (I5) |<x|rho_S|y>| <= (load of the vertical line x=(x+y)/2)/s  (entries are Fourier coefficients of fibres);
 (I6) Tr(A_u A_v A_w A_z) = q [u-v+w-z=0] psi(c [u-w, v-w]) for a fixed c in F_p (fitted, then checked),
      where [(a,b),(a2,b2)] = Tr(a b2 - a2 b); result: c = 2. (I3 checked for all classes at q <= 11, for 5 classes at q = 13, 27.)
Usage: python3 scripts/t1_identities.py   (from this memo's directory)"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from gfq import GF
from wlib import psi_table, rho, A_op, wigner, random_like, affine_loads

rng = np.random.default_rng(44)
for (p, r) in [(3, 2), (11, 1), (13, 1), (3, 3)]:
    F = GF(p, r); q = F.q; Psi = psi_table(F)
    us = [(int(a), int(b)) for a, b in rng.integers(0, q, (6, 2))]
    ops = {u: A_op(F, u, Psi) for u in us}
    e1 = max(abs(np.trace(ops[u] @ ops[v]) - (q if u == v else 0)) for u in us for v in us)
    e1 = max(e1, max(np.abs(ops[u] - ops[u].conj().T).max() for u in us),
             max(np.abs(ops[u] @ ops[u] - np.eye(q)).max() for u in us), max(abs(np.trace(ops[u]) - 1) for u in us))
    s = 2 * q + 3
    A = random_like(rng, q, s)
    R = rho(F, A, Psi)
    W = wigner(F, R, Psi)
    e2 = np.abs(W - A / s).max()
    # (I3): lines y = m x + c and x = c
    def line_pts(m, c):
        if m == q:
            return [(c, y) for y in range(q)]
        return [(x, int(F.add[F.mul[m, x], c])) for x in range(q)]
    e3 = 0.0; vecs = {}
    L = affine_loads(F, A)
    for m in range(q + 1):
        for c in range(q):
            P = sum(A_op(F, u, Psi) for u in line_pts(m, c)) / q
            e3 = max(e3, np.abs(P @ P - P).max(), abs(np.trace(P) - 1), abs(np.real(np.trace(P @ R)) - L[m, c] / s))
            if c == 0:
                w, V = np.linalg.eigh(P); vecs[m] = V[:, -1]
        if q > 11 and m > 3:
            break
    mub = max(abs(abs(np.vdot(vecs[m], vecs[n])) ** 2 - 1 / q) for m in vecs for n in vecs if m != n)
    e4 = abs(np.trace(R @ R).real - q / s)
    xs = np.arange(q)
    amid = F.mul[F.add[xs[:, None], xs[None, :]], F.half]
    e5 = (np.abs(R) - A.sum(1)[amid] / s).max()
    # (I6)
    def symp(u, v):
        return int(F.tr[F.add[F.mul[u[0], v[1]], F.neg[F.mul[v[0], u[1]]]]])
    def sub(u, v):
        return (int(F.add[u[0], F.neg[v[0]]]), int(F.add[u[1], F.neg[v[1]]]))
    def addv(u, v):
        return (int(F.add[u[0], v[0]]), int(F.add[u[1], v[1]]))
    w0 = np.exp(2j * np.pi / p)
    cs = []
    for _ in range(12):
        u, v, w = [tuple(int(t) for t in rng.integers(0, q, 2)) for _ in range(3)]
        z = addv(sub(u, v), w)
        t = np.trace(A_op(F, u, Psi) @ A_op(F, v, Psi) @ A_op(F, w, Psi) @ A_op(F, z, Psi)) / q
        sv = symp(sub(u, w), sub(v, w))
        ok = [c for c in range(p) if abs(t - w0 ** ((c * sv) % p)) < 1e-8]
        cs.append(set(ok) if sv else set(range(p)))
        zbad = addv(z, (1, 0))
        assert abs(np.trace(A_op(F, u, Psi) @ A_op(F, v, Psi) @ A_op(F, w, Psi) @ A_op(F, zbad, Psi))) < 1e-8
    c = set.intersection(*cs)
    print(f"q={q:3d}: I1 err {e1:.1e}  I2 err {e2:.1e}  I3 err {e3:.1e}  MUB err {mub:.1e}  I4 err {e4:.1e}  "
          f"I5 max(|rho|-load/s) {e5:.1e} (<=0 expected)  I6 c in {sorted(c)} (c = 2 at every q tested)", flush=True)
