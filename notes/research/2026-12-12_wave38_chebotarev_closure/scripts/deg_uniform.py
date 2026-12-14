"""Degree-uniform test: unions of k random curves of degree D = p^theta.
Prints skew/(sigma*N), sigma = (der(D)/D!)^k, and relative error * sqrt(p) / k.
Usage: python3 deg_uniform.py p trials k1,k2,.. D1,D2,...
"""
import sys
import numpy as np
from plane import nlines, random_curve, der_ratio
from skew_stats import union_hits


def main():
    p = int(sys.argv[1]); trials = int(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(',')]
    Ds = [int(x) for x in sys.argv[4].split(',')]
    rng = np.random.default_rng(777 + p)
    print("p D theta k trial npts skew sigmaN ratio relerr*sqrt(p)/k maxload")
    for D in Ds:
        th = np.log(D) / np.log(p)
        for k in ks:
            for t in range(trials):
                while True:
                    curves = [random_curve(p, D, rng) for _ in range(k)]
                    tot, ok, npts = union_hits(p, curves)
                    if ok:
                        break
                skew = int((tot == 0).sum())
                sN = der_ratio(D) ** k * nlines(p)
                r = skew / sN
                print(f"{p} {D} {th:.3f} {k} {t} {npts} {skew} {sN:.1f} {r:.4f} "
                      f"{(r-1)*np.sqrt(p)/k:.3f} {int(tot.max())}", flush=True)


if __name__ == "__main__":
    main()
