"""N1: exact checks of the harmonic identities of section 2.
Singer model: L = S (correlation) D, FFT(L) = FFT(S) conj(FFT(D)), |FFT(D)|^2 = p off 0,
transfer  sum_lines (L - P_H L)^2 = p |S| (1 - E_H(S))  for every subgroup H of Z_N.
Torus model: L(a,b) = sum f^(chi,psi) J(chi,psi) conj(chi(a) psi(b)) on generic lines,
transfer  mean|L - P_H L|^2 = p * (non-degenerate mass of f - P_H f) + (degenerate mass)."""
import sys, numpy as np
from pgp import singer, singer_D, divisors
rng = np.random.default_rng(7)
out = []
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

for p in (5, 7, 11, 13, 23):
    N = p * p + p + 1
    idx, pos, M = singer(p)
    D = singer_D(p, idx)
    d = np.zeros(N); d[D] = 1
    Dh = np.fft.fft(d)
    flat = np.max(np.abs(np.abs(Dh[1:]) ** 2 - p))
    worst = 0.0; worst_tr = 0.0
    for trial in range(5):
        s = np.zeros(N); S = rng.choice(N, size=int(2.5 * p), replace=False); s[S] = 1
        L = np.array([s[(D + a) % N].sum() for a in range(N)])
        Lh = np.fft.fft(L); Sh = np.fft.fft(s)
        worst = max(worst, np.max(np.abs(Lh - Sh * np.conj(Dh))))
        for dd in divisors(N):
            if dd in (1, N): continue
            # H = dd Z_N (order N/dd)
            H = np.arange(0, N, dd)
            PS = np.mean([np.roll(s, h) for h in H], axis=0)
            PL = np.mean([np.roll(L, h) for h in H], axis=0)
            E = np.mean([np.dot(s, np.roll(s, h)) for h in H]) / s.sum()
            lhs = np.sum((L - PL) ** 2); rhs = p * s.sum() * (1 - E); rhs2 = p * np.sum((s - PS) ** 2)
            worst_tr = max(worst_tr, abs(lhs - rhs), abs(lhs - rhs2))
    pr('Singer p=%d N=%d |D|=%d  max||D^|^2-p|=%.2e  max|L^-S^conj(D^)|=%.2e  max transfer error=%.2e' % (
        p, N, len(D), flat, worst, worst_tr))

def torus_check(p):
    n = p - 1
    g = next(a for a in range(2, p) if all(pow(a, n // f, p) != 1 for f in range(2, n + 1) if n % f == 0 and all(f % r for r in range(2, f))))
    POW = np.array([pow(g, k, p) for k in range(n)]); LOG = np.zeros(p, dtype=np.int64); LOG[POW] = np.arange(n)
    # Jacobi sums J[j,k] = sum_{x+y=1, x,y != 0} chi_j(x) psi_k(y), chi_j(g^u) = e(j u / n)
    J = np.zeros((n, n), dtype=complex)
    for x in range(2, p):
        y = (1 - x) % p
        u, v = LOG[x], LOG[y]
        J += np.outer(np.exp(2j * np.pi * np.arange(n) * u / n), np.exp(2j * np.pi * np.arange(n) * v / n))
    jj, kk = np.meshgrid(np.arange(n), np.arange(n), indexing='ij')
    deg = ((jj == 0) | (kk == 0) | ((jj + kk) % n == 0)) & ~((jj == 0) & (kk == 0))
    J2 = np.abs(J) ** 2
    err_mod = max(np.max(np.abs(J2[~deg & ~((jj == 0) & (kk == 0))] - p)), np.max(np.abs(J2[deg] - 1)))
    werr = 0.0; terr = 0.0
    for trial in range(4):
        f = (rng.random((n, n)) < 2.5 / p).astype(float)   # f[u,v] = 1_S(g^u, g^v)
        # loads on generic lines a x + b y = 1, a = g^A, b = g^B
        L = np.zeros((n, n))
        for A in range(n):
            for B in range(n):
                a, b = POW[A], POW[B]
                tot = 0
                for u in range(n):
                    x = POW[u]; r = (1 - a * x) % p
                    if r == 0: continue
                    y = r * pow(int(b), p - 2, p) % p
                    tot += f[u, LOG[y]]
                L[A, B] = tot
        fh = np.fft.fft2(f) / n ** 2          # fh[j,k] = (1/n^2) sum f e(-(ju+kv)/n) = f^(chi_j, psi_k)
        # predicted L(A,B) = sum_{j,k} fh[j,k] J[j,k] conj(chi_j(a) psi_k(b))
        Lp = np.fft.fft2(fh * J)              # sum fh J e(-(jA + kB)/n)
        werr = max(werr, np.max(np.abs(Lp - L)))
        # transfer for H = H_{s,t}^{(e)} = {(e s m, e t m)} : use several (s,t,e)
        for (s_, t_, e_) in ((1, 2, 1), (1, 3, 1), (1, 2, 2), (2, 3, 1), (1, n - 1, 1), (0, 1, 1)):
            if n % e_: continue
            H = [((e_ * s_ * m) % n, (e_ * t_ * m) % n) for m in range(n // e_)]
            H = list(set(H))
            Pf = np.mean([np.roll(np.roll(f, h0, 0), h1, 1) for h0, h1 in H], axis=0)
            PL = np.mean([np.roll(np.roll(L, -h0, 0), -h1, 1) for h0, h1 in H], axis=0)
            gh = np.fft.fft2(f - Pf) / n ** 2
            lhs = np.mean((L - PL) ** 2)
            rhs = p * np.sum(np.abs(gh[~deg]) ** 2) + np.sum(np.abs(gh[deg]) ** 2)
            terr = max(terr, abs(lhs - rhs))
    pr('Torus p=%d: max | |J|^2 - (p or 1) | = %.2e ; Jacobi load formula max err = %.2e ; transfer max err = %.2e' % (p, err_mod, werr, terr))

for p in (7, 11, 13):
    torus_check(p)
open('../out/identities.txt', 'w').write('\n'.join(out) + '\n')
