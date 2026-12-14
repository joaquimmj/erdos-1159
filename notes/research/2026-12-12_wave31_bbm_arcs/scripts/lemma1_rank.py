"""Lemma 1 check: weightings w (mod a prime d) of the points of PG(2,q) whose
line loads are all congruent to one constant lambda mod d.
Solution space of [A | -1] (w, lambda) = 0 over F_d.  Prediction (counting):
if d does not divide q, the space is spanned by w = const (dim 1, or dim 2 if
the constant also... see output); if d | q, extra solutions (e.g. Baer subplanes,
unitals) may exist."""
import sys
import numpy as np
from plane import Plane


def rank_mod(M, d):
    M = M.copy() % d
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), d - 2, d)
        M[r] = (M[r] * inv) % d
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r:
                M[i] = (M[i] - M[i, c] * M[r]) % d
        r += 1
        if r == rows:
            break
    return r


if __name__ == '__main__':
    out = []
    for q in [5, 7, 9, 11, 13, 25, 27]:
        P = Plane(q)
        n = P.N
        A = np.zeros((n, n + 1), dtype=np.int64)
        for j, L in enumerate(P.lines):
            A[j, L] = 1
        for d in [2, 3, 5, 7]:
            A[:, n] = d - 1  # -1 mod d
            rk = rank_mod(A, d)
            dim = n + 1 - rk
            line = f"q={q:3d} d={d}: dim{{(w,lambda): Aw = lambda*1 mod d}} = {dim}  (d|q: {q % d == 0})"
            print(line, flush=True)
            out.append(line)
