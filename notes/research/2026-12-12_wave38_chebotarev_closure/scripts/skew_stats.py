"""Skew-line counts for unions of k random curves of degree D in PG(2,p).

For each (p, D, k) and several random seeds: number of lines of PG(2,p) missing Gamma(F_p),
compared with the Entin/Chebotarev main term sigma*(p^2+p+1), sigma = prod der(d_i)/d_i!.
Prints the normalised errors (skew - main)/p and /p^{3/2}, and also M = max over points P
not on Gamma of the number of skew lines through P (sampled over all affine points).
Usage: python3 skew_stats.py D kmax trials p1 p2 ...
"""
import sys
import numpy as np
from plane import nlines, line_hits_affine_fast, add_infinite_points, curve_points, random_curve, der_ratio


def union_hits(p, curves):
    tot = np.zeros(nlines(p), dtype=np.int32)
    ok = True
    npts = 0
    for co in curves:
        xs, ys, sl, vt = curve_points(p, co)
        c = line_hits_affine_fast(p, xs, ys)
        add_infinite_points(p, c, sl, vt)
        D = max(i + j + k for (i, j, k) in co)
        n = len(xs) + len(sl) + int(vt)
        npts += n
        # reject: line component (some line fully on curve) or too few points
        if c.max() > D or n < p + 1 - (D - 1) * (D - 2) * np.sqrt(p) - D:
            ok = False
        tot += c
    return tot, ok, npts


def max_skew_through_point(p, skewmask):
    """max over affine points P of #skew lines through P (skew lines given as mask over line indices)."""
    a = np.arange(p, dtype=np.int64)
    best = 0
    sk = skewmask.astype(np.int32)
    nv = sk[:p * p].reshape(p, p)  # nv[a, b]
    vert = sk[p * p:p * p + p]
    for x0 in range(p):
        # for each y0: sum_a nv[a, (y0 - a x0) % p] + vert[x0]
        cols = (np.arange(p)[None, :] - (a * x0)[:, None]) % p  # [a, y0]
        s = nv[a[:, None], cols].sum(axis=0) + vert[x0]
        best = max(best, int(s.max()))
    return best


def main():
    D = int(sys.argv[1]); kmax = int(sys.argv[2]); trials = int(sys.argv[3])
    ps = [int(x) for x in sys.argv[4:]]
    rng = np.random.default_rng(12345 + 1000 * D)
    sig1 = der_ratio(D)
    print(f"# D={D} der(D)/D!={sig1:.6f}")
    print("p k trial npts skew main err/p err/p^1.5 Mmax Mmax/(sigma p)")
    for p in ps:
        for k in range(1, kmax + 1):
            for t in range(trials):
                while True:
                    curves = [random_curve(p, D, rng) for _ in range(k)]
                    tot, ok, npts = union_hits(p, curves)
                    if ok:
                        break
                skew = int((tot == 0).sum())
                sigma = sig1 ** k
                main = sigma * nlines(p)
                e = skew - main
                M = max_skew_through_point(p, tot == 0) if (t == 0 and p <= 251) else -1
                print(f"{p} {k} {t} {npts} {skew} {main:.1f} {e/p:.3f} {e/p**1.5:.4f} {M} "
                      f"{(M/(sigma*p) if M>=0 else -1):.3f}", flush=True)


if __name__ == "__main__":
    main()
