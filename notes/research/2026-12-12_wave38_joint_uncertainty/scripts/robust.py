"""Tao's inequality has no l^2-robust form on Z/p (Proposition R of memo.md), and the epsilon-supports of the
pencil spectra of witnesses equal those of random sets.

Part 1: for f on Z/p, T_eps(f) = least number of points carrying >= 1 - eps of sum |f|^2.  Report
T_eps(f) + T_eps(fhat) against p + 1 for (a) the periodised Gaussian exp(-pi t^2 / p) (an eigenvector of the
DFT, so both terms are equal), (b) the 0/1 interval indicator 1_[0, k), k = round(sqrt p).
Part 2: for each pencil of a chart, the eps-support (eps = 0.1) of ghat on F_p^* as a fraction of p - 1;
witnesses against random sets of the same size.
Usage: python3 scripts/robust.py   (from the repository root; seconds)."""
import sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF
from sets import Plane, read_triples, from_triples, random_set, PRIME_WITNESSES


def eps_support(v, eps):
    w = np.sort(np.abs(v) ** 2)[::-1]
    c = np.cumsum(w)
    return int(np.searchsorted(c, (1 - eps) * c[-1]) + 1)


def part1():
    print("# Part 1: eps-supports on Z/p (eps = 1e-3 and 1e-6)")
    for p in [101, 1009, 10007, 100003]:
        t = np.arange(p)
        tt = np.minimum(t, p - t).astype(float)
        gauss = sum(np.exp(-np.pi * (tt + k * p) ** 2 / p) for k in (-1, 0, 1))
        k = int(round(p ** 0.5))
        ind = (t < k).astype(float)
        out = []
        for eps in (1e-3, 1e-6):
            for name, f in (("gauss", gauss), ("interval", ind)):
                fh = np.fft.fft(f)
                out.append(f"{name}(eps={eps:g}): {eps_support(f, eps)}+{eps_support(fh, eps)}")
        print(f"p={p:6d} p+1={p + 1:6d}  " + "  ".join(out))


def part2(eps=0.1):
    print(f"# Part 2: mean / min eps-support fraction of pencil spectra on F_p^* (eps = {eps}), standard chart")
    rng = random.Random(7)
    for path, p, C in PRIME_WITNESSES:
        Pl = Plane(GF(p))
        S = from_triples(Pl, read_triples(path))
        for name, T in (("witness", S), ("random", random_set(Pl, len(S), rng))):
            A, I = Pl.chart(T)
            H = np.fft.fft2(A.astype(float))
            fr = []
            for m in range(p + 1):
                # radial line of frequencies orthogonal to the lines of class m (y = m x + b) or vertical
                n = (-m % p, 1) if m < p else (1, 0)
                vals = np.array([H[(s * n[0]) % p, (s * n[1]) % p] for s in range(1, p)])
                fr.append(eps_support(vals, eps) / (p - 1))
            print(f"p={p:3d} {name:8s} |S|={len(T):4d} mean {np.mean(fr):.3f} min {np.min(fr):.3f}")


if __name__ == '__main__':
    part1()
    part2()
