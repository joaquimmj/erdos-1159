"""Trace norm ||rho_S||_1 (= 1 iff rho_S >= 0) of YES sets at q = 9, 27 and of prime witnesses, against
5 random affine sets of the same size, the random-matrix prediction (8/3pi) q/sqrt(s), and two lower bounds:
  Hoelder  ||rho||_1 >= (Tr rho^2)^{3/2} / (Tr rho^4)^{1/2},
  energy   ||rho||_1 >= (q/s) * sqrt(s^3 / E(S))          (Tr rho^4 <= q E(S)/s^4, I6),
and mu_max = s*lambda_max/q = max over unit vectors psi of the Wigner mass sum_{u in S} W_psi(u).
Usage: python3 scripts/t2_tracenorm.py   (from this memo's directory; reads repo witness files)"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from gfq import GF
from wlib import ROOT, psi_table, rho, read_triples, from_homog, proj_loads, tracenorm, energy, random_like, RMT

rng = np.random.default_rng(1159)


def baer9(F):
    return [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a, b, c) != (0, 0, 0)]


def unital9(F):
    return [(a, b, c) for a in range(9) for b in range(9) for c in range(9)
            if (a, b, c) != (0, 0, 0) and F.add[F.add[F.pw(a, 4), F.pw(b, 4)], F.pw(c, 4)] == 0]


def twograph(F):
    q = F.q
    A = np.zeros((q, q), dtype=bool)
    for x in range(q):
        c = F.pw(x, 3)
        A[x, c] = True
        A[x, F.neg[c]] = True
    best = None
    for m in range(q + 1):
        I = np.zeros(q + 1, dtype=bool); I[m] = True
        pl = proj_loads(F, A, I)
        if pl.min() >= 1 and (best is None or pl.max() < best[0]):
            best = (pl.max(), I)
    return A, best[1]


def stats(F, A, Psi):
    s = int(A.sum()); q = F.q
    R = rho(F, A, Psi)
    t, ev = tracenorm(R)
    t4 = float(np.real(np.trace(R @ R @ R @ R)))
    hold = (q / s) ** 1.5 / np.sqrt(t4)
    E = energy(F, A)
    return dict(s=s, t=t, hold=hold, eb=(q / s) * np.sqrt(s ** 3 / E), mu=ev.max() * s / q, E=E / s ** 3)


def run(name, F, A, I, out):
    Psi = psi_table(F)
    pl = proj_loads(F, A, I)
    st = stats(F, A, Psi)
    rs = [stats(F, random_like(rng, F.q, st['s']), Psi) for _ in range(5)]
    rt = np.array([x['t'] for x in rs]); rE = np.array([x['E'] for x in rs]); rmu = np.array([x['mu'] for x in rs])
    z = (st['t'] - rt.mean()) / max(rt.std(ddof=1), 1e-12)
    pred = RMT * F.q / np.sqrt(st['s'])
    line = (f"{name:24s} q={F.q:4d} loads {pl.min()}..{pl.max()} s_aff={st['s']:5d} k={st['s']/F.q:4.2f} | "
            f"||rho||_1={st['t']:6.3f} rand {rt.mean():6.3f}+-{rt.std(ddof=1):5.3f} (z={z:+6.1f}) RMT {pred:6.3f} | "
            f"Hoelder>={st['hold']:5.3f} energy>={st['eb']:5.3f} | E/s^3={st['E']:.4f} (rand {rE.mean():.4f}) | "
            f"mu_max={st['mu']:.3f} (rand {rmu.mean():.3f})")
    print(line, flush=True); out.append(line)


def main():
    out = []
    F9, F27 = GF(3, 2), GF(3, 3)
    run("q9 Baer PG(2,3)", F9, *from_homog(F9, baer9(F9)), out)
    run("q9 Hermitian unital", F9, *from_homog(F9, unital9(F9)), out)
    run("q27 two-graph +-x^3", F27, *twograph(F27), out)
    C5 = os.path.join(ROOT, "notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/")
    W = os.path.join(ROOT, "notes/research/2026-12-11_sweep_p41_151/witnesses/")
    files = [(os.path.join(ROOT, "results/q11_cap4.txt"), 11), (os.path.join(ROOT, "results/q13_cap5.txt"), 13),
             (os.path.join(ROOT, "results/q17_cap5.txt"), 17)]
    for p in (19, 23, 29, 31, 37, 43):
        fs = sorted(f for f in os.listdir(C5) if f.startswith(f"PG2_{p}_cap5_"))
        if fs:
            files.append((C5 + fs[0], p))
    files += [(W + "p41_K5.txt", 41), (W + "p59_K7.txt", 59), (W + "p101_K7.txt", 101), (W + "p139_K7.txt", 139)]
    for path, p in files:
        F = GF(p)
        run(f"p{p} {os.path.basename(path)[:18]}", F, *from_homog(F, read_triples(path)), out)


if __name__ == "__main__":
    main()
