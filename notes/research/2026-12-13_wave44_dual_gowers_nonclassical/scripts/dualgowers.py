"""Normalised Gowers statistics of the centred dual load f = h - E h on the group F_q^2 of
line parameters (m,b) (line y = m x + b; h includes the point at infinity of slope m).

N_d(f) = |G| * ||f||_{U^d}^{2^d} / (E f^2)^{2^{d-1}},  G = F_q^2 (as F_p^{2r}).
For random-like f the cubes with some h_i = 0 give N_d ~ d (degenerate level).
N_2 and N_3 are exact; N_d for d >= 4 is estimated by sampling d-2 shifts.
Also: nu_c = #{t : f(t - z) = f(z)} (central symmetries), nu_t = #{t != 0 : f(z+t) = f(z)}."""
import os
import sys
import numpy as np
sys.dont_write_bytecode = True
from gf import GF, loads

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, *[os.pardir] * 4))


def group_array(F, h2d):
    """h2d[m,b] -> array on F_p^{2r} indexed by digit vectors of m and b."""
    if F.r == 1:
        return np.asarray(h2d, dtype=float)
    p, r, q = F.p, F.r, F.q
    arr = np.zeros((p,) * (2 * r))
    idx = tuple(F.digs[:, k][:, None].repeat(q, 1) for k in range(r)) + \
        tuple(F.digs[:, k][None, :].repeat(q, 0) for k in range(r))
    arr[idx] = h2d
    return arr


def dual_load(F, A, I):
    _, cls = loads(F, A, I)
    h = cls[:F.q].astype(float) + I[:F.q, None]
    return group_array(F, h)


def _u2_4(g):
    """|G| ||g||_{U^2}^4 = sum |ghat|^4 / |G|^3."""
    return float((np.abs(np.fft.fftn(g)) ** 4).sum()) / g.size ** 3


def _roll(f, t):
    return np.roll(f, [-x for x in t], axis=tuple(range(f.ndim)))


def N_stats(f, d_max=3, nsamp=3000, rng=None, n3samp=None):
    """n3samp=None: N3 exact; else the shift t=0 term exactly plus n3samp sampled nonzero shifts."""
    f = f - f.mean()
    v = float((f ** 2).mean())
    out = {'N2': _u2_4(f) / v ** 2}
    if d_max >= 3:
        if n3samp is None:
            tot = 0.0
            for t in np.ndindex(*f.shape):
                tot += _u2_4(f * _roll(f, t))
            out['N3'] = tot / f.size / v ** 4
        else:
            t0 = _u2_4(f * f)
            vals = []
            while len(vals) < n3samp:
                t = tuple(int(rng.integers(n)) for n in f.shape)
                if any(t):
                    vals.append(_u2_4(f * _roll(f, t)))
            out['N3'] = (t0 + (f.size - 1) * float(np.mean(vals))) / f.size / v ** 4
            out['N3_se'] = (f.size - 1) * float(np.std(vals)) / np.sqrt(n3samp) / f.size / v ** 4
    for d in range(4, d_max + 1):
        tot = 0.0
        for _ in range(nsamp):
            g = f
            for _k in range(d - 2):
                t = tuple(int(rng.integers(n)) for n in f.shape)
                g = g * _roll(g, t)
            tot += _u2_4(g)
        out[f'N{d}'] = tot / nsamp / v ** (2 ** (d - 1))
    return out, v


def symmetries(f, tol=1e-9):
    """nu_c: number of t with f(t-z) = f(z) for all z; nu_t: nonzero periods."""
    f = f - f.mean()
    S2 = float((f ** 2).sum())
    fh = np.fft.fftn(f)
    conv = np.real(np.fft.ifftn(fh * fh))       # sum_z f(z) f(t - z)
    corr = np.real(np.fft.ifftn(fh * np.conj(fh)))  # sum_z f(z) f(z + t)
    nu_c = int((np.abs(conv - S2) < tol * max(1, S2)).sum())
    nu_t = int((np.abs(corr - S2) < tol * max(1, S2)).sum()) - 1
    return nu_c, nu_t


def random_set(F, s, rng):
    q = F.q
    A = np.zeros(q * q, dtype=bool)
    A[rng.choice(q * q, s, replace=False)] = True
    return A.reshape(q, q), np.zeros(q + 1, dtype=bool)


def compare(name, F, A, I, rng, nrand=3, d_max=3, nsamp=3000, log=print, n3samp=None):
    f = dual_load(F, A, I)
    w, v = N_stats(f, d_max, nsamp, rng, n3samp)
    nc, nt = symmetries(f)
    s = int(A.sum() + I.sum())
    rs = [N_stats(dual_load(F, *random_set(F, s, rng)), d_max, nsamp, rng, n3samp)[0] for _ in range(nrand)]
    keys = [k for k in w if not k.endswith('_se')]
    mu = {k: np.mean([r[k] for r in rs]) for k in keys}
    sd = {k: np.std([r[k] for r in rs]) for k in keys}
    pred3 = 3 + nc + 3 * nt
    line = f"{name:30s} s={s:4d} var={v:5.2f} nu_c={nc:3d} nu_t={nt:3d} | " + "  ".join(
        f"{k}={w[k]:8.3f} (rnd {mu[k]:6.3f}+-{sd[k]:5.3f})" for k in keys) + \
        f" | N3 - (3+nu_c+3nu_t) = {w.get('N3', float('nan')) - pred3:+.3f}"
    log(line)
    return w, mu, sd, nc, nt
