"""Linear-forms / Fourier diagnostics of (1..C)-sets in PG(2,q).
Usage: python3 analyze.py  (run from the repository root; reads repo witness files, writes to stdout)
For every witness S:
  * line-load spectrum, check 1 <= load <= C;
  * factorial line moments m_j = E_l (X)_j / kappa^j, j=1..C+1 (kappa = mean projective load);
  * Fourier: max_{xi != 0} |hat 1_S(xi)| relative to sqrt(s ln N) and to random sets of equal size,
    number of exactly vanishing coefficients, number of constant-load parallel classes;
  * normalised additive energy E(S) N / s^4 (U^2 norm^4 of 1_S/delta) vs random;
  * padded majorant U = S_aff + random points, |U| = lam q: normalised factorial moments of U
    (the averaged linear-forms condition) against random U' of equal size; target alpha^{C+1}.
"""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF, set_from_homog, loads, fourier, falling

rng = np.random.default_rng(1159)


def read_triples(path):
    T = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        a, b, c = map(int, line.split()[:3])
        T.append((a, b, c))
    return T


def baer9(F):
    pts = set()
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if (a, b, c) != (0, 0, 0):
                    v = (a, b, c)
                    # normalise in F_q (subfield F_3 = {0,1,2})
                    k = next(x for x in v if x)
                    ki = F.inv[k]
                    pts.add(tuple(int(F.mul[ki, x]) for x in v))
    return list(pts)


def unital9(F):
    def pw(x, e):
        y = 1
        for _ in range(e):
            y = F.mul[y, x]
        return y
    pts = set()
    q = F.q
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if (a, b, c) == (0, 0, 0):
                    continue
                if F.add[F.add[pw(a, 4), pw(b, 4)], pw(c, 4)] == 0:
                    k = next(x for x in (a, b, c) if x)
                    ki = F.inv[k]
                    pts.add(tuple(int(F.mul[ki, x]) for x in (a, b, c)))
    return list(pts)


def twograph27(F):
    q = F.q
    A = np.zeros((q, q), dtype=bool)
    for x in range(q):
        c = F.mul[x, F.mul[x, x]]
        A[x, c] = True
        A[x, F.neg[c]] = True
    best = None
    for m in range(q + 1):
        I = np.zeros(q + 1, dtype=bool)
        I[m] = True
        pl, _ = loads(F, A, I)
        if pl.min() >= 1 and (best is None or pl.max() < best[0]):
            best = (pl.max(), I.copy())
    return A, best[1]


def random_set(q, s):
    A = np.zeros(q * q, dtype=bool)
    A[rng.choice(q * q, s, replace=False)] = True
    return A.reshape(q, q)


def fourier_stats(F, A):
    H = fourier(F, A)
    N = F.q ** 2
    s = A.sum()
    mag = np.abs(H)
    mag0 = mag.copy()
    mag0[0, 0] = 0
    zeros = int((mag0 < 1e-7).sum()) - 1  # exclude xi=0 itself
    energy = (mag ** 4).sum() / N
    return mag0.max(), zeros, energy * N / s ** 4


def analyze(name, F, A, I, C, nrand=8, lams=(2, 4, 8)):
    q = F.q
    pl, cls = loads(F, A, I)
    s = int(A.sum() + I.sum())
    saff = int(A.sum())
    ok = pl.min() >= 1 and pl.max() <= C
    spec = {int(k): int(v) for k, v in zip(*np.unique(pl, return_counts=True))}
    kappa = pl.mean()
    mj = [falling(pl, j).mean() / kappa ** j for j in range(1, C + 2)]
    # constant-load affine parallel classes
    const = int(sum(1 for d in range(q + 1) if cls[d].min() == cls[d].max()))
    fmax, zeros, en = fourier_stats(F, A)
    rf, rz, ren = [], [], []
    for _ in range(nrand):
        R = random_set(q, saff)
        a, b, c = fourier_stats(F, R)
        rf.append(a); rz.append(b); ren.append(c)
    N = q * q
    print(f"== {name}: q={q} C={C} |S|={s} (affine {saff}) blocking&cap ok={ok} spectrum={spec}")
    print(f"   kappa={kappa:.4f}  factorial-moment ratios m_j=E(X)_j/kappa^j: " +
          " ".join(f"{j}:{v:.4f}" for j, v in enumerate(mj, 1)))
    print(f"   Fourier max|f^|={fmax:.2f}  /sqrt(s lnN)={fmax/math.sqrt(saff*math.log(N)):.3f}"
          f"  random mean {np.mean(rf):.2f} (sd {np.std(rf):.2f})  ratio={fmax/np.mean(rf):.3f}")
    print(f"   vanishing coeffs (xi!=0): {zeros}  random mean {np.mean(rz):.1f};"
          f"  constant-load affine classes: {const}/{q+1}")
    print(f"   U2: E(S)N/s^4={en:.4f}  random {np.mean(ren):.4f} (sd {np.std(ren):.4f});"
          f"  1+2/kap_aff^2 approx {1+2*(q/saff)**2:.4f}")
    # padded majorant: affine lines only
    aff_loads_S = cls.ravel()
    for lam in lams:
        target = lam * C * q  # |U| = lam*C*q, so mean affine load = lam*C
        if target > N // 2:
            continue
        free = np.flatnonzero(~A.ravel())
        add = rng.choice(free, target - saff, replace=False)
        U = A.ravel().copy(); U[add] = True; U = U.reshape(q, q)
        _, clsU = loads(F, U, np.zeros(q + 1, dtype=bool))
        R = random_set(q, target)
        _, clsR = loads(F, R, np.zeros(q + 1, dtype=bool))
        mu = target / q
        alpha = saff / target
        dU = [falling(clsU.ravel(), k).mean() / mu ** k - 1 for k in range(1, C + 2)]
        dR = [falling(clsR.ravel(), k).mean() / mu ** k - 1 for k in range(1, C + 2)]
        print(f"   padded majorant lam={lam*C}: alpha={alpha:.4f} alpha^(C+1)={alpha**(C+1):.2e}; "
              f"LFC error m_k-1 (S+rand | rand):")
        print("      " + "  ".join(f"k={k}:{a:+.2e}|{b:+.2e}" for k, a, b in zip(range(1, C + 2), dU, dR)))
    return dict(name=name, q=q, C=C, s=s, ok=bool(ok), mj=mj, fmax_ratio=fmax / np.mean(rf),
                zeros=zeros, rz=float(np.mean(rz)), en=en, ren=float(np.mean(ren)))


def main():
    root = os.getcwd()
    jobs = []
    F9 = GF(3, 2)
    A, I = set_from_homog(F9, baer9(F9)); jobs.append(("q9 Baer PG(2,3)", F9, A, I, 4))
    A, I = set_from_homog(F9, unital9(F9)); jobs.append(("q9 Hermitian unital", F9, A, I, 4))
    F27 = GF(3, 3)
    A, I = twograph27(F27); jobs.append(("q27 two-graph (x,+-x^3)+1", F27, A, I, 4))
    W = "notes/research/2026-12-11_sweep_p41_151/witnesses/"
    C5 = "notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/"
    files = [("results/q11_cap4.txt", 11, 4), (C5 + "PG2_23_cap5_s55_1.txt", 23, 5),
             (C5 + "PG2_29_cap5_s78_1.txt", 29, 5),
             ("notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt", 31, 5),
             (W + "p41_K5.txt", 41, 5), (W + "p59_K7.txt", 59, 7), (W + "p101_K7.txt", 101, 7),
             ("notes/research/2026-12-12_wave24_kcensus/witnesses/p151_K8_kr_3.txt", 151, 8)]
    for path, p, C in files:
        F = GF(p)
        A, I = set_from_homog(F, read_triples(os.path.join(root, path)))
        jobs.append((f"p{p} {os.path.basename(path)}", F, A, I, C))
    for name, F, A, I, C in jobs:
        analyze(name, F, A, I, C)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
