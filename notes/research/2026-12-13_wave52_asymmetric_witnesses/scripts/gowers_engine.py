"""Exact N3 of the dual load on G = F_p^2 (prime p) with the pencil-collapsed / rest split.
Dual chart: non-vertical lines y = m x + b of the affine chart z = 1, h(m, b) = |S n line|.
f = h - mean(h), v = mean(f^2).
  T_full = sum over all cubes (x, h1, h2, h3) in G^4 of prod f  (raw, via FFT over h1),
  T_pen  = cubes whose nonzero directions span one 1-dim subgroup L (pencil-collapsed), all-zero cube once,
  N3_X   = |G| * (T_X / |G|^4) / v^4,  X in {full, pen, rest = full - pen}.
"""
import numpy as np


def dual_load(S, p):
    """S: int array (n,3) of normalised projective points. Returns h[m, b] for lines y = m x + b."""
    h = np.zeros((p, p), dtype=np.int64)
    m = np.arange(p)
    for (x, y, z) in S:
        # line y = m x + b passes through (x:y:z) iff y = m x + b z
        if z % p:
            iz = pow(int(z), p - 2, p)
            xa, ya = x * iz % p, y * iz % p
            b = (ya - m * xa) % p
            h[m, b] += 1
        else:
            # point at infinity (x:y:0): on y = m x + b iff y = m x (mod p) for all b
            if x % p:
                mm = (y * pow(int(x), p - 2, p)) % p
                h[mm, :] += 1
            # (0:1:0) = V_inf lies on no non-vertical line
    return h


def cube_sum_2d(f, p, batch=64):
    """raw U3 cube sum over G = Z_p^2: sum_{h1} sum_xi |DFT(f * f(.+h1))(xi)|^4 / |G|."""
    G = p * p
    tot = 0.0
    # h1 and -h1 give equal contributions; representatives: h1 = 0, and half of the rest
    reps = [(0, 0)]
    seen = set([(0, 0)])
    for a in range(p):
        for c in range(p):
            if (a, c) in seen:
                continue
            seen.add((a, c)); seen.add(((-a) % p, (-c) % p))
            reps.append((a, c))
    w = np.array([1.0] + [2.0] * (len(reps) - 1))
    for i in range(0, len(reps), batch):
        R = reps[i:i + batch]
        arr = np.stack([f * np.roll(np.roll(f, -a, 0), -c, 1) for a, c in R])
        F = np.abs(np.fft.rfft2(arr)) ** 4          # last axis half spectrum, length p//2+1 (p odd)
        F[:, :, 1:] *= 2.0                           # conjugate-symmetric columns counted twice
        tot += float((F.sum(axis=(1, 2)) * w[i:i + batch]).sum())
    return tot / G


def cube_sum_1d_rows(M, p, kb=16):
    """M: (ncos, p) rows; returns sum over rows of the raw U3 cube sum on Z_p (shifts k batched)."""
    tot = 0.0
    idx = np.arange(p)
    for k0 in range(0, p, kb):
        ks = np.arange(k0, min(p, k0 + kb))
        g = M[None, :, :] * M[:, (idx[None, :] + ks[:, None]) % p].transpose(1, 0, 2)
        F = np.abs(np.fft.rfft(g, axis=2)) ** 4
        F[:, :, 1:] *= 2.0
        tot += float(F.sum())
    return tot / p


def pencil_sum(f, p):
    j = np.arange(p)
    c = np.arange(p)
    tot = 0.0
    for t in range(p):          # direction (1, t): cosets {(j, c + j t)}
        M = f[j[None, :] % p, (c[:, None] + j[None, :] * t) % p]
        tot += cube_sum_1d_rows(M, p)
    M = f[c[:, None], j[None, :]]   # direction (0, 1): cosets {(c, j)}
    tot += cube_sum_1d_rows(M, p)
    tot -= p * float((f ** 8).sum())
    return tot


def n3_split(h, p):
    f = h.astype(float) - h.mean()
    v = float((f ** 2).mean())
    G = p * p
    Tf = cube_sum_2d(f, p)
    Tp = pencil_sum(f, p)
    nrm = lambda T: G * (T / G ** 4) / v ** 4
    return dict(N3=nrm(Tf), N3pen=nrm(Tp), N3rest=nrm(Tf - Tp), v=v)


def n3_bruteforce(f):
    """definition check for tiny p (O(|G|^4))."""
    p = f.shape[0]
    import itertools
    tot = 0.0
    pts = [(a, b) for a in range(p) for b in range(p)]
    for x in pts:
        for h1 in pts:
            for h2 in pts:
                for h3 in pts:
                    pr = 1.0
                    for e in itertools.product((0, 1), repeat=3):
                        pr *= f[(x[0] + e[0]*h1[0] + e[1]*h2[0] + e[2]*h3[0]) % p,
                                (x[1] + e[0]*h1[1] + e[1]*h2[1] + e[2]*h3[1]) % p]
                    tot += pr
    return tot
