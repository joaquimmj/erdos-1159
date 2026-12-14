"""Test: is the weight-D 'quadratic defect vector' u_L = (x_L-1)(x_L-4) (C = 4) in the r-ary pencil code
C_r = span over F_r of the pencil vectors (columns of the line-point incidence matrix), r = char(q)?
If u were in C_p at a prime p, it would be a codeword of weight D ~ 3p (small-weight theory applies).
Also reports dist info: rank increase when u is appended, and the same for the linear vector x - 1."""
import sys, numpy as np
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A
def rank_mod(M, r):
    M = M.copy() % r; rows, cols = M.shape; rk = 0
    for c in range(cols):
        piv = None
        for i in range(rk, rows):
            if M[i, c] % r: piv = i; break
        if piv is None: continue
        M[[rk, piv]] = M[[piv, rk]]
        inv = pow(int(M[rk, c]), r - 2, r)
        M[rk] = (M[rk] * inv) % r
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != rk: M[i] = (M[i] - M[i, c] * M[rk]) % r
        rk += 1
        if rk == rows: break
    return rk
R = '../../'
cases = [(5, '../../../../drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt'),
         (7, R + '2026-12-12_wave32_mobius_helfgott/data/q7_cap4.txt'),
         (11, R + '2026-12-12_wave32_mobius_helfgott/data/q11_cap4.txt'), (9, None), (27, None)]
for q, path in cases:
    P = PG2(q); r = P.F.p
    S = S_A(P) if path is None else read_homog(P, path)
    x = P.loads(S).astype(np.int64)
    G = P.inc.T.astype(np.int64)          # rows = pencils (vectors indexed by lines)
    base = rank_mod(G, r)
    u = (x - 1) * (x - 4)
    lin = x - 1
    ru = rank_mod(np.vstack([G, u[None, :]]), r)
    rl = rank_mod(np.vstack([G, lin[None, :]]), r)
    pairs = x * (x - 1) // 2
    rp = rank_mod(np.vstack([G, pairs[None, :]]), r)
    print(f"q={q} r={r} s={len(S)} rank C_r={base} (expected (q^2+q+2)/2={(q*q+q+2)//2} for q prime) | "
          f"wt(u mod r)={int((u % r != 0).sum())} u in C_r: {ru == base} | x-1 in C_r: {rl == base} | C(x,2) in C_r: {rp == base}")
