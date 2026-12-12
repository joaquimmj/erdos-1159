#!/usr/bin/env python3
"""Singer subgroups of index m (order d = N/m, N = p^2+p+1) in PG(2,p): J-point correlations of the base-line
profile L(gamma) = #{z in l0 : log(z) = gamma mod m}, gamma in Z_m.

For distinct nonzero shifts h_2..h_J:  C_J(h) = sum_gamma L(gamma) L(gamma+h_2) ... L(gamma+h_J)
counts ordered J-tuples of points of l0 in prescribed relative classes (distinct automatically).
Statistics reported, for J = 3 (all pairs) and J = 4 (random sample):
  mean, max|C_J - mean| / mean, std(C_J - mean) / sqrt(mean)
for the Singer profile and for a random-phase profile (same Fourier magnitudes, independent uniform phases).
Conjecture J_J (memo, section 4) asks for max|C_J - mean| = o(p) when m is comparable to p.
Also checks |L^(chi)|^2 = p for every nontrivial character chi of Z_m (Gauss-sum identity).
Usage: python3 singer_corr.py p1 p2 ...   (default list inside)
"""
import sys, random
import numpy as np
from sympy import factorint

def find_field(p):
    # F_{p^3} = F_p[x]/(x^3 - a x - b) irreducible; returns (a, b)
    for a in range(p):
        for b in range(1, p):
            if irreducible(a, b, p):
                return a, b

def irreducible(a, b, p):
    # cubic x^3 - a x - b irreducible over F_p iff no root
    for x in range(p):
        if (x * x * x - a * x - b) % p == 0: return False
    return True

def mul(u, v, a, b, p):
    # (u0+u1 x+u2 x^2)(v0+v1 x+v2 x^2) mod x^3 = a x + b
    c = [0] * 5
    for i in range(3):
        for j in range(3):
            c[i + j] += u[i] * v[j]
    # x^4 = a x^2 + b x ; x^3 = a x + b
    c[2] += a * c[4]; c[1] += b * c[4]
    c[1] += a * c[3]; c[0] += b * c[3]
    return (c[0] % p, c[1] % p, c[2] % p)

def normalize(u, p):
    for k in (2, 1, 0):
        if u[k]:
            iv = pow(u[k], p - 2, p); return tuple(x * iv % p for x in u)

def singer_logs(p):
    a, b = find_field(p)
    N = p * p + p + 1
    fac = list(factorint(N).keys())
    # find g whose image generates F_{p^3}^*/F_p^* (order N projectively)
    for cand in [(c0, 1, 0) for c0 in range(p)] + [(c0, c1, 1) for c0 in range(p) for c1 in range(p)]:
        logs = {}
        cur = (1, 0, 0); ok = True
        for i in range(N):
            key = normalize(cur, p)
            if key in logs: ok = False; break
            logs[key] = i
            cur = mul(cur, cand, a, b, p)
        if ok and len(logs) == N: return logs, (a, b)
    raise RuntimeError

def profile(p, logs, m):
    L = np.zeros(m, dtype=np.int64)
    # l0 = span(1, x): points (u, v, 0) projectively
    pts = [(1, 0, 0)] + [(u, 1, 0) for u in range(p)]
    for z in pts: L[logs[normalize(z, p)] % m] += 1
    return L

def stats(L, rng, nsamp4=3000):
    m = len(L); Lf = np.fft.fft(L)
    # J = 3: C3[h2,h3] = sum_g L(g) L(g+h2) L(g+h3)
    C3 = np.zeros((m, m))
    for h2 in range(m):
        V = L * np.roll(L, -h2)
        C3[h2] = np.real(np.fft.ifft(np.conj(np.fft.fft(V)) * Lf))
    mask = np.ones((m, m), bool); mask[0, :] = False; mask[:, 0] = False; np.fill_diagonal(mask, False)
    E3 = C3[mask]; mu3 = E3.mean(); d3 = E3 - mu3
    r3 = (mu3, np.abs(d3).max() / mu3, d3.std() / np.sqrt(mu3))
    # J = 4 sampled
    vals = []
    for _ in range(nsamp4):
        h = rng.sample(range(1, m), 3)
        vals.append(float(np.sum(L * np.roll(L, -h[0]) * np.roll(L, -h[1]) * np.roll(L, -h[2]))))
    vals = np.array(vals); mu4 = vals.mean(); d4 = vals - mu4
    r4 = (mu4, np.abs(d4).max() / mu4, d4.std() / np.sqrt(mu4))
    return r3, r4

def main(primes, lam_range=(0.7, 4.5)):
    rng = random.Random(7)
    for p in primes:
        N = p * p + p + 1
        divs = sorted(d for d in range(2, N) if N % d == 0)
        ms = [m for m in divs if lam_range[0] <= (p + 1) / m <= lam_range[1]]
        if not ms: print(f'p={p}: no m with lambda in range; divisors {divs[:8]}'); continue
        logs, _ = singer_logs(p)
        for m in ms:
            L = profile(p, logs, m)
            # Gauss-sum check
            F = np.abs(np.fft.fft(L)) ** 2
            gerr = float(np.abs(F[1:] - p).max())
            r3, r4 = stats(L, rng)
            # random baseline (2 samples)
            rb = []
            for _ in range(2):
                # random-phase baseline: same |L^| (p+1 at 0, sqrt(p) elsewhere), uniform conjugate-symmetric phases
                th = np.array([rng.random() for _ in range(m)]) * 2 * np.pi
                ph = np.exp(1j * th); ph[0] = 1
                for k in range(1, m): ph[m - k] = np.conj(ph[k]) if k < m - k else ph[m - k]
                if m % 2 == 0: ph[m // 2] = 1 if rng.random() < .5 else -1
                spec = np.sqrt(p) * ph; spec[0] = p + 1
                Lr = np.real(np.fft.ifft(spec))
                rb.append(stats(Lr, rng, nsamp4=1000))
            fmt = lambda r: f'mean={r[0]:.2f} max|dev|/mean={r[1]:.3f} std/sqrt(mean)={r[2]:.2f}'
            print(f'p={p} m={m} d={N//m} lambda={(p+1)/m:.2f} max||L^|^2-p|={gerr:.1e} P(L=0)={np.mean(L==0):.3f}')
            print(f'   J=3 Singer: {fmt(r3)}   random: ' + ' | '.join(fmt(x[0]) for x in rb))
            print(f'   J=4 Singer: {fmt(r4)}   random: ' + ' | '.join(fmt(x[1]) for x in rb), flush=True)

if __name__ == '__main__':
    primes = [int(x) for x in sys.argv[1:]] or [37, 67, 79, 107, 137, 191, 211, 263, 283, 331, 373]
    main(primes)
