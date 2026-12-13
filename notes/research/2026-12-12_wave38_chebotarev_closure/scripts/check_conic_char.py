"""Check Lemma 4.1: for a nondegenerate conic x^T M x = 0 over F_p (p odd) and a line with dual
coordinates l, the line is external iff chi(-l^T adj(M) l) = -1, tangent iff l^T adj(M) l = 0.
Also checks the Theorem C lower bound against exact counts for k random conics."""
import sys
import numpy as np
from consts import thmC_lower


def lines(p):
    L = []
    for a in range(p):
        for b in range(p):
            L.append((a, b, 1))
    for a in range(p):
        L.append((a, 1, 0))
    L.append((1, 0, 0))
    return np.array(L, dtype=np.int64)


def points(p):
    return lines(p)  # same normal form


def chi(v, p):
    v %= p
    r = pow(int(v), (p - 1) // 2, p)
    return 0 if v == 0 else (1 if r == 1 else -1)


def adj3(M, p):
    A = np.zeros((3, 3), dtype=np.int64)
    for i in range(3):
        for j in range(3):
            m = np.delete(np.delete(M, j, 0), i, 1)
            A[i, j] = ((-1) ** (i + j) * (m[0, 0] * m[1, 1] - m[0, 1] * m[1, 0])) % p
    return A


def main():
    rng = np.random.default_rng(31)
    for p in (101, 103, 151):
        Ls = lines(p); Ps = points(p)
        bad = 0
        for trial in range(3):
            while True:
                M = rng.integers(0, p, (3, 3)); M = (M + M.T) % p
                if round(np.linalg.det(M)) % p != 0 and int(np.round(np.linalg.det(M.astype(float)))) % p != 0:
                    break
            A = adj3(M, p)
            Qv = np.einsum('ni,ij,nj->n', Ps, M, Ps) % p
            onc = Ps[Qv == 0]
            inc = (Ls @ onc.T) % p == 0  # lines x points-on-conic
            nmeet = inc.sum(axis=1)
            qs = np.einsum('ni,ij,nj->n', Ls, A, Ls) % p
            for n, qv in zip(nmeet, qs):
                c = chi(-int(qv), p)
                pred = 1 if c == 0 else (2 if c == 1 else 0)
                bad += (pred != n)
        print(f"p={p}: per-line mismatches {bad} (3 conics)")
        # Theorem C check
        for k in (1, 2, 3, 4):
            tot = np.zeros(len(Ls), dtype=np.int64)
            for _ in range(k):
                while True:
                    M = rng.integers(0, p, (3, 3)); M = (M + M.T) % p
                    if int(np.round(np.linalg.det(M.astype(float)))) % p != 0:
                        break
                Qv = np.einsum('ni,ij,nj->n', Ps, M, Ps) % p
                onc = Ps[Qv == 0]
                tot += ((Ls @ onc.T) % p == 0).sum(axis=1)
            sk = int((tot == 0).sum())
            print(f"  k={k} skew={sk} 2^-k N={len(Ls)/2**k:.1f} ThmC_LB={thmC_lower(p,k):.1f}")


if __name__ == "__main__":
    main()
