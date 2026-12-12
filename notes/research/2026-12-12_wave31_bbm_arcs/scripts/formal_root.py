"""BBM formal-root propagation test (prime q = p only).
Given S, a line l_inf, d and r: move l_inf to z = 0, compute for each slope
m in F_p the power sums p_k(m) = sum_{x in S_aff} (b - m a)^k (k < p-1), the
virtual power sums s_k = p_k/d and, by Newton, the elementary symmetric
functions e_j(m) of the virtual multiset.  Lemma 2 (memo): if D is a set of
(d,r)-pure slopes, then e_j(m) = 0 for ALL m whenever M < j < min(|D|, p-1),
M = (N_aff - r p)/d.  Prints, for each j, the number of m with e_j(m) = 0.
Usage: python3 formal_root.py q C file d r [line_index]"""
import sys
from plane import Plane
from census import load_set


def to_affine(P, S, j):
    q = P.q
    u, v, w = P.pts[j]           # dual coordinates of line j
    rows = [(u, v, w)]
    for e in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        cand = rows + [e]
        if len(cand) == 3 or True:
            rows_try = cand
        # keep e if independent of current rows
        import numpy as np
        M = np.array(rows_try, dtype=np.int64)
        if np.linalg.matrix_rank(M) == len(rows_try) and True:
            # rank over Q is fine only as a heuristic; check det mod q later
            rows = rows_try
        if len(rows) == 3:
            break
    G = [rows[1], rows[2], rows[0]]  # new z = u x + v y + w z
    det = (G[0][0]*(G[1][1]*G[2][2]-G[1][2]*G[2][1]) - G[0][1]*(G[1][0]*G[2][2]-G[1][2]*G[2][0])
           + G[0][2]*(G[1][0]*G[2][1]-G[1][1]*G[2][0])) % q
    assert det != 0
    aff, inf = [], []
    for i in S:
        x = P.pts[i]
        y = [sum(G[a][b] * x[b] for b in range(3)) % q for a in range(3)]
        if y[2] == 0:
            inf.append(y)
        else:
            iz = pow(y[2], q - 2, q)
            aff.append((y[0] * iz % q, y[1] * iz % q))
    return aff, inf


def pure_slopes(aff, inf, q, d, r):
    infslopes = set()
    for y in inf:
        if y[0] != 0:
            infslopes.add(y[1] * pow(y[0], q - 2, q) % q)
    D = []
    for m in range(q):
        if m in infslopes:
            continue
        cnt = [0] * q
        for a, b in aff:
            cnt[(b - m * a) % q] += 1
        if all(c % d == r for c in cnt):
            D.append(m)
    return D


def e_seq(aff, q, d, m, K):
    invd = pow(d, q - 2, q)
    s = [0] * (K + 1)
    for k in range(1, K + 1):
        s[k] = sum(pow((b - m * a) % q, k, q) for a, b in aff) * invd % q
    e = [1] + [0] * K
    for k in range(1, K + 1):
        acc = 0
        for i in range(1, k + 1):
            acc += (-1) ** (i - 1) * e[k - i] * s[i]
        e[k] = acc * pow(k, q - 2, q) % q
    return e


if __name__ == '__main__':
    q, C, path, d, r = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    P = Plane(q)
    S = load_set(path, P, False)
    loads = P.loads(S)
    best = None
    lines = [int(sys.argv[6])] if len(sys.argv) > 6 else range(len(P.lines))
    for j in lines:
        aff, inf = to_affine(P, S, j)
        D = pure_slopes(aff, inf, q, d, r)
        if best is None or len(D) > len(best[1]):
            best = (j, D, aff, inf)
    j, D, aff, inf = best
    N = len(aff)
    M = (N - r * q) / d
    K = q - 2
    print(f"q={q} d={d} r={r} line={j} N_aff={N} |D|={len(D)} D={D} M={M}")
    E = [e_seq(aff, q, d, m, K) for m in range(q)]
    J = min(len(D), q - 1)
    for jj in range(1, K + 1):
        z = sum(1 for m in range(q) if E[m][jj] == 0)
        zD = sum(1 for m in D if E[m][jj] == 0)
        tag = "  <-- predicted identically 0" if M < jj < J else ""
        print(f"  j={jj:2d}: #m with e_j(m)=0: {z}/{q}  (on D: {zD}/{len(D)}){tag}")
