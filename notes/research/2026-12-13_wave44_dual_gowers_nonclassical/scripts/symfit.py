"""Exact reflection identity check and symmetry predictor for N3.
Identity (|G| odd):  ||f||_{U^3}^8 = E_t ||F_t||_{U^2}^4,  F_t(a) = f(a) f(t - a).
Predictor: P3 = 3 + sum_t c_t^4 + 3 sum_{t != 0} tau_t^4, with c_t = sum_z f(z)f(t-z)/sum f^2 (partial
central symmetry about t/2) and tau_t = sum_z f(z)f(z+t)/sum f^2 (partial period t)."""
import os
import sys
import numpy as np
sys.dont_write_bytecode = True
from gf import GF, set_from_homog, read_triples, twograph, baer9, unital9
import dualgowers as D


def neg_index(f):
    """array g with g[z] = f[-z] on (Z/p)^n."""
    g = f
    for ax in range(f.ndim):
        n = f.shape[ax]
        g = np.take(g, (-np.arange(n)) % n, axis=ax)
    return g


def reflection_N3(f):
    f = f - f.mean()
    v = float((f ** 2).mean())
    fn = neg_index(f)
    tot = 0.0
    for t in np.ndindex(*f.shape):
        Ft = f * D._roll(fn, tuple(-x for x in t))   # f(a) * f(t - a)
        tot += D._u2_4(Ft)
    return tot / f.size / v ** 4


def predictor(f):
    f = f - f.mean()
    S2 = float((f ** 2).sum())
    fh = np.fft.fftn(f)
    c = np.real(np.fft.ifftn(fh * fh)) / S2
    tau = np.real(np.fft.ifftn(fh * np.conj(fh))) / S2
    tau.flat[0] = 0.0
    return 3 + float((c ** 4).sum()) + 3 * float((tau ** 4).sum()), float(c.max()), float(np.abs(tau).max())


if __name__ == '__main__':
    R = D.REPO
    W16 = os.path.join(R, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit')
    SW = os.path.join(R, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
    cases = [('q9 Baer', GF(3, 2), 'baer'), ('q9 unital', GF(3, 2), 'unital'), ('q27 two-graph', GF(3, 3), 'tg'),
             ('p11 cap4', GF(11), os.path.join(R, 'results/q11_cap4.txt')),
             ('p13 cap5', GF(13), os.path.join(R, 'results/q13_cap5.txt'))]
    for p, s in [(17, 33), (19, 33), (23, 69), (31, 75), (31, 77), (37, 84), (37, 93), (43, 101)]:
        cases.append((f'p{p} s{s}', GF(p), os.path.join(W16, f'PG2_{p}_cap5_s{s}_1.txt')))
    cases += [('p41 K5', GF(41), os.path.join(SW, 'p41_K5.txt')), ('p59 K7', GF(59), os.path.join(SW, 'p59_K7.txt'))]
    rng = np.random.default_rng(5)
    for name, F, src in cases:
        if src == 'baer':
            A, I = set_from_homog(F, baer9(F))
        elif src == 'unital':
            A, I = set_from_homog(F, unital9(F))
        elif src == 'tg':
            A, I = twograph(F)
        else:
            A, I = set_from_homog(F, read_triples(src))
        f = D.dual_load(F, A, I)
        n3 = D.N_stats(f, 3)[0]['N3']
        n3r = reflection_N3(f) if f.size <= 1500 else float('nan')
        P, cmax, tmax = predictor(f)
        print(f'{name:16s} N3={n3:8.3f}  N3(reflection form)={n3r:8.3f}  P3={P:8.3f}  N3-P3={n3-P:+.3f}  '
              f'max c_t={cmax:.3f} max|tau_t|={tmax:.3f}', flush=True)
