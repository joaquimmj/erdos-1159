"""Pure-phase model of the two-graph dual load and its exact Gowers norms.
Identity (checked here): f = w^P + w^{-P} + 1/q - 1[b=0] - 2*1[m=0],  P(m,b) = Tr(m^a b),  a = 3(q-3)/4 mod (q-1),
where f = h - E h is the two-graph dual load (q = 3^r, r odd).
||w^P||_{U^d}^{2^d} is computed exactly by phase_event.c (cube event count), validated against complex FFT here."""
import os, sys, subprocess, tempfile, itertools, time
import numpy as np
from common import GF, HERE, dual_load, to_group
from twograph import twograph

_B = {}


def pe_binary():
    if 'pe' not in _B:
        dd = tempfile.mkdtemp(prefix='w46pe_')
        out = os.path.join(dd, 'pe')
        subprocess.check_call(['gcc', '-O3', '-march=native', '-o', out, os.path.join(HERE, 'phase_event.c')],
                              stderr=subprocess.DEVNULL)
        _B['pe'] = out
    return _B['pe']


def exponent(q):
    return (3 * (q - 3) // 4) % (q - 1)


def Mtable(F, a):
    return F.powv(np.arange(F.q), a)


def phase_U(F, M, d):
    """exact ||w^{Tr(M(m) b)}||_{U^d}^{2^d} as a fraction count / q^{d+1}."""
    inp = f'{F.q} {d}\n' + ' '.join(map(str, M.tolist())) + '\n' + ' '.join(map(str, F.powv(np.arange(F.q), 3).tolist())) + '\n'
    C = int(subprocess.run([pe_binary()], input=inp.encode(), capture_output=True, check=True).stdout.split()[0])
    return C, C / F.q ** (d + 1)


def phase_array(F, M):
    """complex array g on F_3^{2r} (axes: digits of m, then digits of b)."""
    q, r = F.q, F.r
    w = np.exp(2j * np.pi / 3)
    P = F.tr[F.mul(np.repeat(M, q), np.tile(np.arange(q), q))].reshape(q, q)   # [m, b]
    g = w ** P
    arr = np.zeros((3,) * (2 * r), dtype=complex)
    idx = tuple(F.digs[:, k][:, None].repeat(q, 1) for k in range(r)) + \
        tuple(F.digs[:, k][None, :].repeat(q, 0) for k in range(r))
    arr[idx] = g
    return arr, P


def fft_U(arr, d):
    """complex Gowers norm ||g||_{U^d}^{2^d} by FFT (exact; for small groups)."""
    n = arr.ndim
    G = arr.size
    ax = tuple(range(1, n + 1))
    shifts = list(itertools.product(range(3), repeat=n))

    def roll(a, t):
        return np.roll(a, [-x for x in t], axis=tuple(range(n)))
    tot = 0.0
    if d == 3:
        batch = np.stack([arr * np.conj(roll(arr, t)) for t in shifts])
        tot = (np.abs(np.fft.fftn(batch, axes=ax)) ** 4).sum() / G ** 4 / G
    elif d == 4:
        for t in shifts:
            g1 = arr * np.conj(roll(arr, t))
            batch = np.stack([g1 * np.conj(roll(g1, s)) for s in shifts])
            tot += (np.abs(np.fft.fftn(batch, axes=ax)) ** 4).sum() / G ** 4
        tot /= G * G
    elif d == 5:
        for t in shifts:
            g1 = arr * np.conj(roll(arr, t))
            for t2 in shifts:
                g2 = g1 * np.conj(roll(g1, t2))
                batch = np.stack([g2 * np.conj(roll(g2, s)) for s in shifts])
                tot += (np.abs(np.fft.fftn(batch, axes=ax)) ** 4).sum() / G ** 4
        tot /= G ** 3
    return tot


def check_identity(r):
    F = GF(3, r)
    q = F.q
    a = exponent(q)
    h = dual_load(F, twograph(F))
    f = h - h.mean()
    P = F.tr[F.mul(np.repeat(Mtable(F, a), q), np.tile(np.arange(q), q))].reshape(q, q)
    w = np.exp(2j * np.pi / 3)
    model = 2 * np.real(w ** P) + 1.0 / q
    model[:, 0] -= 1
    model[0, :] -= 2
    return float(np.abs(model - f).max())


if __name__ == '__main__':
    for r in (3, 5):
        print(f'identity f = w^P + w^-P + 1/q - 1[b=0] - 2*1[m=0] at q = 3^{r}: max error {check_identity(r):.2e}')
    # validation of the event count against complex FFT (exact, small q)
    for r, a, ds in ((2, 5, (3, 4, 5)), (2, 8, (3, 4, 5)), (2, 7, (3, 4, 5)), (2, 2, (3, 4)),
                     (3, 18, (3, 4)), (3, 5, (3,)), (3, 1, (3,))):
        F = GF(3, r)
        M = Mtable(F, a)
        arr, _ = phase_array(F, M)
        for d in ds:
            t = time.time()
            C, U = phase_U(F, M, d)
            Uf = fft_U(arr, d)
            print(f'q={F.q} a={a} d={d}: event {U:.10f}  fft {Uf:.10f}  ({time.time()-t:.1f}s)', flush=True)
