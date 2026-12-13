"""Semicircle test: normalised even moments M_m = (s^m / q) * sum_i (lambda_i - 1/q)^{2m} of rho_S, against the
Catalan numbers 1, 2, 5, 14 (the semicircle of radius 2/sqrt(s), i.e. a GUE-like rho with entry variance 1/(q s)),
and ||rho_S||_1 / (q/sqrt(s)) (Cauchy-Schwarz maximum = 1; semicircle 8/(3 pi) = 0.849).
Usage: python3 scripts/t4_semicircle.py   (from this memo's directory; q = 243 part takes about 20 s)"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from gfq import GF
from wlib import ROOT, psi_table, rho, read_triples, from_homog, tracenorm, random_like

rng = np.random.default_rng(7)


def moments(F, A, Psi):
    s = A.sum(); q = F.q
    t, ev = tracenorm(rho(F, A, Psi))
    c = ev - 1 / q
    return [float((s ** m / q) * (c ** (2 * m)).sum()) for m in (1, 2, 3, 4)], t / (q / np.sqrt(s))


def show(name, F, A, Psi):
    M, rel = moments(F, A, Psi)
    R = [moments(F, random_like(rng, F.q, int(A.sum())), Psi) for _ in range(3)]
    Mr = np.mean([x[0] for x in R], 0); relr = np.mean([x[1] for x in R])
    print(f"{name:22s} q={F.q:4d} M_1..4 = {' '.join(f'{x:6.2f}' for x in M)}  (random {' '.join(f'{x:6.2f}' for x in Mr)}; "
          f"Catalan 1 2 5 14)  ||rho||_1/(q/sqrt s) = {rel:.3f} (random {relr:.3f})", flush=True)


for r in (3, 5):
    F = GF(3, r); Psi = psi_table(F); q = F.q
    A = np.zeros((q, q), dtype=bool)
    for x in range(q):
        A[x, F.pw(x, 3)] = True; A[x, F.neg[F.pw(x, 3)]] = True
    show(f"two-graph r={r}", F, A, Psi)
C5 = os.path.join(ROOT, "notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/")
W = os.path.join(ROOT, "notes/research/2026-12-11_sweep_p41_151/witnesses/")
for path, p in [(C5 + "PG2_31_cap5_s75_1.txt", 31), (C5 + "PG2_43_cap5_s101_1.txt", 43), (W + "p101_K7.txt", 101),
                (W + "p139_K7.txt", 139)]:
    F = GF(p); Psi = psi_table(F)
    show(f"p{p} witness", F, from_homog(F, read_triples(path))[0], Psi)
