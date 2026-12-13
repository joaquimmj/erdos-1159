"""(a) random (1..C)-sets by annealing from random starts (cap mode);
(b) moment-relaxation test MNO_4(C): anneal sets of fixed size so that (m3/m1^3, m4/m1^4) enters the
    exact (1..C) moment polygon; report how far from (1..C) the resulting sets are, and their spectra.
usage: python3 run_random.py <mode cap|moment> <q> [<C> ...] ; prints TSV rows."""
import sys
import numpy as np
import pg, measure

mode, q = sys.argv[1], int(sys.argv[2])
Cs = [int(c) for c in sys.argv[3:]]
P = pg.Plane(q)
lab = pg.singer_labels(P)
rng = np.random.default_rng(q)
KEYS = ["size", "Lmin", "Lmax", "skew", "T_ratioF", "T_ex_max", "T_ex_ord", "T_Ebig", "T_Ebig_ord", "T_menergy",
        "T_menergy_rand", "A_maxA", "A_flatA", "maxS", "sing_ex", "sing_ord"]


def rho(P, S, j):
    L, m = measure.moments(P, S, J=j)
    s, N, q = len(S), P.N, P.q
    ex = 1.0
    for i in range(j):
        ex *= (q + 1 - i) * (s - i) / (N - i)
    return m[j - 1] / ex


def row(tag, C, S, extra):
    r = measure.full_report(P, S, rng, R=20, lab=lab)
    L = P.loads(S)
    vals = [("%.4g" % r[k]) if isinstance(r[k], (float, np.floating)) else str(r[k]) for k in KEYS]
    over = int((L > C).sum())
    print("\t".join([tag, str(q), str(C)] + vals + [str(over), "%.3f" % rho(P, S, 3), "%.3f" % rho(P, S, 4), extra]),
          flush=True)


if mode == "cap":
    for C in Cs:
        for seed in range(3):
            size0 = int(round(C / 2 * q))
            obj, S = measure.run_anneal(P, f"{C} 1.0 {size0}", seed + 1, 4 * 10 ** 7, 1.5, 0.05, 0)
            if obj < 0.5:
                row(f"capanneal_seed{seed+1}", C, S, "found")
            else:
                print(f"capanneal_seed{seed+1}\t{q}\t{C}\tFAILED obj={obj}", flush=True)
elif mode == "moment":
    N = P.N
    for C in Cs:
        best = None
        for s in range(q, C * q + 1):
            V = measure.region(C, s, q)
            if not V:
                continue
            ex3 = ex4 = 1.0
            m1 = s * (q + 1) / N
            for i in range(4):
                f = (q + 1 - i) * (s - i) / (N - i)
                if i < 3:
                    ex3 *= f
                ex4 *= f
            d = measure.polydist(ex3 / m1 ** 3, ex4 / m1 ** 4, V)
            if best is None or d < best[0]:
                best = (d, s, V)
        d0, s, V = best
        tail = f"{s} {len(V)} " + " ".join(f"{a:.12f} {b:.12f}" for a, b in V)
        for seed in range(2):
            obj, S = measure.run_anneal(P, tail, seed + 1, 2 * 10 ** 7, 0.02, 1e-5, 1)
            row(f"momentanneal_seed{seed+1}_d0={d0:.4f}", C, S, f"final_dist={obj:.2e}")
