"""Exact N3 of the dual load on G = F_p^2 (p odd prime) and its main strata.

Dual chart: non-vertical lines y = m x + b, h(m, b) = |S n line|, f = h - mean, v = mean(f^2).
  N3    = |G| ||f||_{U3}^8 / v^4 = T / (|G|^3 v^4),  T = sum over all cubes (x, h1, h2, h3) in G^4 of prod f.
  PhiE  = sum_x (A(x)/A(0))^4,  A(x) = sum_z f(z) f(z+x)       (elation / face-pair stratum; appears 3 times)
  PhiH  = sum_x (B(x)/A(0))^4,  B(x) = sum_z f(z) f(x-z)       (harmonic-homology / antipodal stratum)
  R     = N3 - 3 PhiE - PhiH                                   (generic remainder, memo Thm 1)
"""
import numpy as np


def norm_pt(v, p):
    for t in (v[2], v[1], v[0]):
        if t % p:
            it = pow(int(t), p - 2, p)
            return tuple(int(x) * it % p for x in v)


def dual_load(S, p):
    """S: iterable of projective points (x, y, z) (normalised or not). h[m, b] for lines y = m x + b z."""
    h = np.zeros((p, p), dtype=np.int64)
    m = np.arange(p)
    for (x, y, z) in S:
        x, y, z = int(x) % p, int(y) % p, int(z) % p
        if z:
            iz = pow(z, p - 2, p)
            xa, ya = x * iz % p, y * iz % p
            h[m, (ya - m * xa) % p] += 1
        elif x:
            h[(y * pow(x, p - 2, p)) % p, :] += 1
    return h


def all_loads(S, p):
    """loads of all p^2+p+1 lines (for verifying (a..C)-sets)."""
    h = dual_load(S, p)
    vert = np.zeros(p, int); inf = 0
    for (x, y, z) in S:
        x, y, z = int(x) % p, int(y) % p, int(z) % p
        if z:
            vert[x * pow(z, p - 2, p) % p] += 1
        else:
            inf += 1
            if x == 0:
                vert += 1
    return np.concatenate([h.ravel(), vert, [inf]])


def cube_sum(f, batch=64):
    """raw T = sum over cubes of prod f over G = Z_p^2 (rows: m, cols: b): sum_{h1} sum_xi |DFT(f f_{h1})|^4 / |G|."""
    p = f.shape[0]
    G = p * p
    reps = [(0, 0)]
    seen = {(0, 0)}
    for a in range(p):
        for c in range(p):
            if (a, c) in seen:
                continue
            seen.add((a, c)); seen.add(((-a) % p, (-c) % p))
            reps.append((a, c))
    w = np.array([1.0] + [2.0] * (len(reps) - 1))
    tot = 0.0
    for i in range(0, len(reps), batch):
        R = reps[i:i + batch]
        arr = np.stack([f * np.roll(np.roll(f, -a, 0), -c, 1) for a, c in R])
        F = np.abs(np.fft.rfft2(arr)) ** 4
        F[:, :, 1:] *= 2.0
        tot += float((F.sum(axis=(1, 2)) * w[i:i + batch]).sum())
    return tot / G


def strata(h):
    """returns dict N3, PhiE, PhiH, R, v (and N2 = sum_x (A/A0)^2, the U2 statistic)."""
    p = h.shape[0]
    G = p * p
    f = h.astype(float) - h.mean()
    v = float((f ** 2).mean())
    T = cube_sum(f)
    N3 = T / (G ** 3 * v ** 4)
    F = np.fft.fft2(f)
    A = np.real(np.fft.ifft2(np.abs(F) ** 2)) * 1.0   # A(x) up to the sign of x (irrelevant for even powers)
    B = np.real(np.fft.ifft2(F * F))
    A0 = A[0, 0]
    PhiE = float(((A / A0) ** 4).sum())
    PhiH = float(((B / A0) ** 4).sum())
    N2 = float(((A / A0) ** 2).sum())
    Q8 = float((np.abs(F) ** 8).sum()) / (G ** 7 * v ** 4)
    ovl = 6 * N2 ** 2 / G - 4 * Q8          # exact inclusion-exclusion of the four loci (memo Theorem 1)
    return dict(N3=N3, PhiE=PhiE, PhiH=PhiH, R=N3 - 3 * PhiE - PhiH, N2=N2, v=v, ovl=ovl,
                Rgen=N3 - 3 * PhiE - PhiH + ovl,
                tmax=float(np.sort(np.abs(A.ravel()))[-2] / A0), cmax=float(np.abs(B).max() / A0))


def read_witness(path, p):
    S = set()
    for ln in open(path):
        t = ln.split()
        if len(t) >= 3 and not t[0].startswith('#'):
            S.add(norm_pt(tuple(int(u) % p for u in t[:3]), p))
    return sorted(S)
