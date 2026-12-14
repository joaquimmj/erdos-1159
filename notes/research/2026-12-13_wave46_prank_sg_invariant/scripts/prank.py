"""Rank of the incidence matrix (k-rich lines of S) x (points of S) over F_l, for any prime l,
and over Q (max of ranks modulo three primes near 10^6).  Self-contained apart from pg2.py
(copied from the wave-44 SG-core directory)."""
import numpy as np, scipy.sparse as sp
from pg2 import lines_of_set

BIG = (1000003, 999983, 1048573)


def rich_rows(F, P, k=3):
    """list of index lists (points of S on each line with >= k points of S)."""
    return [l for l in lines_of_set(F, P).values() if len(l) >= k]


def dense_rank_mod(A, l):
    A = np.array(A, dtype=np.int64) % l
    r, n = A.shape
    rank = 0
    for c in range(n):
        if rank == r:
            break
        nz = np.nonzero(A[rank:, c])[0]
        if len(nz) == 0:
            continue
        piv = rank + nz[0]
        if piv != rank:
            A[[rank, piv]] = A[[piv, rank]]
        inv = pow(int(A[rank, c]), l - 2, l)
        A[rank] = (A[rank] * inv) % l
        col = A[:, c].copy(); col[rank] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            A[idx] = (A[idx] - np.outer(col[idx], A[rank])) % l
        rank += 1
    return rank


def sparse_matrix(rows, n):
    data, ri, ci = [], [], []
    for i, l in enumerate(rows):
        ri += [i] * len(l); ci += list(l)
    return sp.csr_matrix((np.ones(len(ri), dtype=np.int64), (ri, ci)), shape=(len(rows), n))


def rank_mod(rows, n, l, rng=np.random.default_rng(1), extra=24):
    """rank over F_l of the 0/1 matrix with given rows (column indices < n)."""
    m = len(rows)
    if m == 0:
        return 0
    M = sparse_matrix(rows, n)
    if m <= n + extra:
        return dense_rank_mod(M.toarray(), l)
    R = rng.integers(0, l, size=(n + extra, m), dtype=np.int64)
    # B = R M, column sums bounded by (max column weight) * l < 2^62 for l < 2^20
    B = np.asarray((M.T @ R.T).T) % l
    return dense_rank_mod(B, l)


def rank_Q(rows, n):
    return max(rank_mod(rows, n, l) for l in BIG)


def free_points(rows, n):
    on = np.zeros(n, bool)
    for l in rows:
        on[list(l)] = True
    return int(n - on.sum())
