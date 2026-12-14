"""Stratified N3: N3 = [t = 0] + [t = (0,c), c != 0: vertical translations] + [t = (k,c), k != 0].
The first two strata are computed exactly, the third exactly (q <= 59) or by sampling (q = 243).
Also the share of each row's energy in its two largest 1-D Fourier coefficients."""
import sys
import numpy as np
sys.dont_write_bytecode = True
from gf import GF, twograph, set_from_homog, read_triples
import dualgowers as D

rng = np.random.default_rng(99)


def strata(F, f, nsamp=None):
    f = f - f.mean()
    v = float((f ** 2).mean())
    r = F.r
    s0 = D._u2_4(f * f)
    sv = 0.0
    shp = f.shape
    # vertical translations: m-digits zero (first r axes), b-digits arbitrary nonzero
    for tb in np.ndindex(*shp[r:]):
        if any(tb):
            sv += D._u2_4(f * D._roll(f, (0,) * r + tb))
    nrest = f.size - F.q
    if nsamp is None:
        sr = 0.0
        for t in np.ndindex(*shp):
            if any(t[:r]):
                sr += D._u2_4(f * D._roll(f, t))
        se = 0.0
    else:
        vals = []
        while len(vals) < nsamp:
            t = tuple(int(rng.integers(n)) for n in shp)
            if any(t[:r]):
                vals.append(D._u2_4(f * D._roll(f, t)))
        sr = nrest * float(np.mean(vals))
        se = nrest * float(np.std(vals)) / np.sqrt(nsamp) / f.size / v ** 4
    G = f.size
    return s0 / G / v ** 4, sv / G / v ** 4, sr / G / v ** 4, se


def row_support(F, A, I):
    """mean over rows m of the share of the row's centred l2-energy carried by its 2 largest
    1-D Fourier coefficients (over the additive group of F_q); 1.0 = row is a function of one trace."""
    from gf import loads
    _, cls = loads(F, A, I)
    h = cls[:F.q].astype(float) + I[:F.q, None]
    p, r, q = F.p, F.r, F.q
    shares = []
    for m in range(q):
        arr = np.zeros((p,) * r)
        arr[tuple(F.digs[:, k] for k in range(r))] = h[m] - h[m].mean()
        e = np.sort((np.abs(np.fft.fftn(arr)) ** 2).ravel())[::-1]
        shares.append(e[:2].sum() / max(e.sum(), 1e-12))
    return float(np.mean(shares)), float(np.min(shares))


if __name__ == '__main__':
    cases = []
    F = GF(3, 3)
    cases.append(('q27 two-graph', F, twograph(F), None))
    cases.append(('q27 random s=54', F, D.random_set(F, 54, rng), None))
    import os
    W16 = os.path.join(D.REPO, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit')
    F = GF(31)
    cases.append(('p31 s75', F, set_from_homog(F, read_triples(os.path.join(W16, 'PG2_31_cap5_s75_1.txt'))), None))
    F = GF(3, 5)
    cases.append(('q243 two-graph', F, twograph(F), 3000))
    cases.append(('q243 random s=486', F, D.random_set(F, 486, rng), 3000))
    for name, F, (A, I), ns in cases:
        f = D.dual_load(F, A, I)
        a, b, c, se = strata(F, f, ns)
        ms, mn = row_support(F, A, I)
        print(f'{name:18s} N3 = {a+b+c:7.3f} = t0 {a:6.3f} + vertical {b:6.3f} + rest {c:6.3f}(+-{se:.3f}) | '
              f'row energy share of top-2 frequencies: mean {ms:.3f}, min {mn:.3f}', flush=True)
