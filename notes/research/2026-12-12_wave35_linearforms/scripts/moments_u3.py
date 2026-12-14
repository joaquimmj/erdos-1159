"""(a) exact random-normalised factorial line moments r_j = E(X)_j(S) / E(X)_j(uniform s-subset),
    E_rand (X)_j = (q+1)_j (s)_j / (N)_j, N = q^2+q+1.  r_1 = r_2 = 1 identically (moment identities).
(b) normalised Gowers U^3 count ||1_S/delta||_{U^3}^8 on the affine part (F_q^2, prime q only),
    against random sets of the same size and the lower bound q^2 / kappa_aff^4 (degenerate cubes).
Run from the repository root."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF, set_from_homog, loads, fourier, falling
from analyze import read_triples, baer9, unital9, twograph27, random_set

rng = np.random.default_rng(7)


def ff(n, j):
    out = 1.0
    for i in range(j):
        out *= (n - i)
    return out


def rj(F, A, I, C):
    q = F.q
    pl, _ = loads(F, A, I)
    s = int(A.sum() + I.sum())
    N = q * q + q + 1
    return [falling(pl, j).sum() / (N * ff(q + 1, j) * ff(s, j) / ff(N, j)) for j in range(1, C + 2)]


def u3(A):
    """sum over x,h1,h2,h3 of prod over the 8 cube vertices, for A on Z_p^2 (affine)."""
    p = A.shape[0]
    f = A.astype(float)
    tot = 0.0
    for a in range(p):
        for b in range(p):
            g = f * np.roll(np.roll(f, -a, 0), -b, 1)  # g(x) = f(x) f(x+h3)
            G = np.fft.fft2(g)
            tot += (np.abs(G) ** 4).sum() / (p * p)  # U^2 count of g
    return tot


def u3norm(A):
    p = A.shape[0]
    N = p * p
    d = A.sum() / N
    return u3(A) / (N ** 4 * d ** 8)


def main():
    F9, F27 = GF(3, 2), GF(3, 3)
    sets = []
    A, I = set_from_homog(F9, baer9(F9)); sets.append(("q9 Baer", F9, A, I, 4))
    A, I = set_from_homog(F9, unital9(F9)); sets.append(("q9 unital", F9, A, I, 4))
    A, I = twograph27(F27); sets.append(("q27 two-graph", F27, A, I, 4))
    W = "notes/research/2026-12-11_sweep_p41_151/witnesses/"
    C5 = "notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/"
    for path, p, C in [("results/q11_cap4.txt", 11, 4), (C5 + "PG2_23_cap5_s55_1.txt", 23, 5),
                       (C5 + "PG2_29_cap5_s78_1.txt", 29, 5), (W + "p41_K5.txt", 41, 5),
                       (W + "p59_K7.txt", 59, 7), (W + "p101_K7.txt", 101, 7),
                       ("notes/research/2026-12-12_wave24_kcensus/witnesses/p151_K8_kr_3.txt", 151, 8)]:
        F = GF(p)
        A, I = set_from_homog(F, read_triples(path)); sets.append((f"p{p} C{C}", F, A, I, C))
    print("(a) r_j = E(X)_j / E_rand(X)_j, j = 1..C+1")
    for name, F, A, I, C in sets:
        r = rj(F, A, I, C)
        print(f"  {name:16s} " + " ".join(f"{v:.4f}" for v in r))
    print("(b) normalised U^3: ||1_S/delta||_{U^3}^8 (affine part), random mean, bound q^2/kappa^4")
    for name, F, A, I, C in sets:
        if F.r != 1 or F.q > 41:
            continue
        p = F.q
        w = u3norm(A)
        rr = [u3norm(random_set(p, int(A.sum()))) for _ in range(3)]
        kap = A.sum() / p
        print(f"  {name:16s} witness {w:10.2f}  random {np.mean(rr):10.2f}  q^2/kappa^4 {p*p/kap**4:8.2f}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
