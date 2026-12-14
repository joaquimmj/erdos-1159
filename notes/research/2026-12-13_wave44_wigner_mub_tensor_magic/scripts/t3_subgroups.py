"""Subgroup states and the char-3 two-graph family (Section 3 of the memo).
Theorem S: for an additive subgroup G of (F_q^2,+) (an F_p-subspace), rho_G = (1/|G|) sum_{u in G} A_u has
  rho_G^2 = (|rad G|/|G|) P with P a projector of rank q/|rad G|,  rad G = G cap G^perp,
  hence ||rho_G||_1 = q / sqrt(|G| |rad G|).
Corollary: for Gamma = {(x, x^3)} in F_{3^r}^2, |rad| = |F_9 cap F_q|, ||rho_Gamma||_1 = sqrt(q/|rad|).
Theorem T: for the two-graph (1..4)-set S_r (r odd), ||rho_S||_1 >= q / (2q 3^{-d} + 1), d = (r-1)/2.
Usage: python3 scripts/t3_subgroups.py [maxr [minr]]   (default 7 2; r = 7 is q = 2187, several minutes)"""
import sys, os, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from gfq import GF
from wlib import psi_table, rho, proj_loads, tracenorm, random_like, RMT

rng = np.random.default_rng(2026)
maxr = int(sys.argv[1]) if len(sys.argv) > 1 else 7
minr = int(sys.argv[2]) if len(sys.argv) > 2 else 2
PART1 = minr <= 2


def symp_rank_rad(F, gens):
    """|rad| of the F_p-span of the given vectors (pairs), via the F_p-Gram matrix of Tr(a b' - a' b)."""
    p = F.p
    n = len(gens)
    Gm = np.array([[F.tr[F.add[F.mul[u[0], v[1]], F.neg[F.mul[v[0], u[1]]]]] for v in gens] for u in gens]) % p
    # rank over F_p
    M = Gm.copy(); rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, n) if M[i, c] % p), None)
        if piv is None:
            continue
        M[[rk, piv]] = M[[piv, rk]]
        M[rk] = (M[rk] * pow(int(M[rk, c]), p - 2, p)) % p
        for i in range(n):
            if i != rk and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[rk]) % p
        rk += 1
    return p ** (n - rk)


def span(F, gens):
    pts = {(0, 0)}
    for g in gens:
        new = set()
        for u in pts:
            v = u
            for _ in range(F.p - 1):
                v = (int(F.add[v[0], g[0]]), int(F.add[v[1], g[1]]))
                new.add(v)
        pts |= new
    return pts


if PART1:
    print("== Theorem S on random F_3-subspaces G of F_q^2 (q = 27, 81): measured ||rho_G||_1 vs q/sqrt(|G||rad G|)", flush=True)
    for r in (3, 4):
        F = GF(3, r); q = F.q; Psi = psi_table(F)
        for dim in (2, r - 1, r, r + 1, 2 * r - 1):
            gens = [tuple(int(t) for t in rng.integers(0, q, 2)) for _ in range(dim)]
            G = span(F, gens)
            if len(G) != 3 ** dim:
                continue
            A = np.zeros((q, q), dtype=bool)
            for a, b in G:
                A[a, b] = True
            t, ev = tracenorm(rho(F, A, Psi))
            rad = symp_rank_rad(F, gens)
            pred = q / np.sqrt(len(G) * rad)
            dist = sorted(set(np.round(np.abs(ev[np.abs(ev) > 1e-9]), 9)))
            print(f"  q={q:3d} dim_F3 G={dim}: |G|={len(G):5d} |rad|={rad:3d}  ||rho||_1={t:8.4f}  formula={pred:8.4f}  "
                  f"rank={int((np.abs(ev) > 1e-9).sum())} (formula {q // rad})  |nonzero eigs|={dist[:3]}", flush=True)

print("\n== Gamma_r = {(x,x^3)} and the two-graph set S_r = Gamma_r cup {(x,-x^3)} (+ one ideal point)", flush=True)
for r in range(minr, maxr + 1):
    t0 = time.time()
    F = GF(3, r); q = F.q; Psi = psi_table(F)
    A1 = np.zeros((q, q), dtype=bool)
    for x in range(q):
        A1[x, F.pw(x, 3)] = True
    t1, ev1 = tracenorm(rho(F, A1, Psi))
    radsz = 9 if r % 2 == 0 else 3
    lam1 = np.abs(ev1).max()
    S = A1.copy()
    for x in range(q):
        S[x, F.neg[F.pw(x, 3)]] = True
    s = int(S.sum())
    lstr = "loads not computed"
    if q <= 243:
        best = None
        for m in range(q + 1):
            I = np.zeros(q + 1, dtype=bool); I[m] = True
            pl = proj_loads(F, S, I)
            if pl.min() >= 1 and (best is None or pl.max() < best):
                best = pl.max()
            if best == 4:
                break
        lstr = f"best projective max load with one ideal point = {best}"
    R = rho(F, S, Psi)
    tS, evS = tracenorm(R)
    d = (r - 1) // 2 if r % 2 else (r - 2) // 2
    bound = q / (2 * q * 3.0 ** (-d) + 1)
    nr = 3 if q <= 243 else 1
    rt = [tracenorm(rho(F, random_like(rng, q, s), Psi))[0] for _ in range(nr)]
    print(f"  r={r} q={q:5d}: ||rho_Gamma||_1={t1:8.4f} sqrt(q/|F9 cap Fq|)={np.sqrt(q / radsz):8.4f} max|eig|={lam1:.5f} "
          f"(3^-d={3.0 ** -d:.5f}) | S: s_aff={s} {lstr}; ||rho_S||_1={tS:8.4f} >= bound {bound:7.3f}; "
          f"random {np.mean(rt):8.4f} (n={nr}), RMT {RMT * q / np.sqrt(s):8.4f}; ratio to sqrt(q) {tS / np.sqrt(q):.3f}  "
          f"[{time.time() - t0:.0f}s]", flush=True)
