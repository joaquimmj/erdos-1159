"""How many extra points E are needed to block all lines skew to a union of k curves?
Greedy set cover of the skew lines by points (upper bound on the minimum |E|), and the
lower bound ceil(#skew / M), M = max #skew lines through a point. Compared with the
Closure-Lemma threshold sigma*p/2 and with p.
Usage: python3 cover.py D trials k1,k2,... p1 p2 ...
"""
import sys
import numpy as np
import scipy.sparse as sp
from plane import nlines, random_curve, der_ratio
from skew_stats import union_hits


def incidence(p):
    """CSR matrix points x lines. Points: affine (x,y) -> x*p+y ; (1:a:0) -> p^2+a ; (0:1:0) -> p^2+p."""
    rows, cols = [], []
    a = np.arange(p, dtype=np.int64)
    X, Y = np.meshgrid(np.arange(p), np.arange(p), indexing='ij')
    X = X.ravel().astype(np.int64); Y = Y.ravel().astype(np.int64)
    pid = X * p + Y
    # non-vertical lines y = a x + b
    rows.append(np.repeat(pid, p)); cols.append((a[None, :] * p + (Y[:, None] - a[None, :] * X[:, None]) % p).ravel())
    rows.append(pid); cols.append(p * p + X)  # vertical
    # points at infinity (1:a:0): lines y = a x + b (all b) and z = 0
    for s in range(p):
        rows.append(np.full(p + 1, p * p + s)); cols.append(np.concatenate([s * p + a, [p * p + p]]))
    rows.append(np.full(p + 1, p * p + p)); cols.append(np.concatenate([p * p + a, [p * p + p]]))
    r = np.concatenate(rows); c = np.concatenate(cols)
    n = nlines(p)
    return sp.csr_matrix((np.ones(len(r), dtype=np.int32), (r, c)), shape=(n, n))


def main():
    D = int(sys.argv[1]); trials = int(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(',')]
    ps = [int(x) for x in sys.argv[4:]]
    rng = np.random.default_rng(4242 + D)
    print("p D k trial skew M lower=ceil(skew/M) greedy sigma*p/2 p")
    for p in ps:
        I = incidence(p)
        for k in ks:
            for t in range(trials):
                while True:
                    curves = [random_curve(p, D, rng) for _ in range(k)]
                    tot, ok, npts = union_hits(p, curves)
                    if ok:
                        break
                unc = (tot == 0).astype(np.int32)
                skew = int(unc.sum())
                cnt = I @ unc
                M = int(cnt.max())
                lower = -(-skew // M) if M > 0 else 0
                g = 0
                while unc.sum() > 0:
                    cnt = I @ unc
                    b = int(np.argmax(cnt))
                    row = I.indices[I.indptr[b]:I.indptr[b + 1]]
                    unc[row] = 0
                    g += 1
                sig = der_ratio(D) ** k
                print(f"{p} {D} {k} {t} {skew} {M} {lower} {g} {sig*p/2:.1f} {p}", flush=True)


if __name__ == "__main__":
    main()
