"""Re-derive kappa(C) and P1(C) of note section 7 from the certificate cells (out/j0_certificate_C*.json), with
40-digit arithmetic (exact rational coefficients; critical points by mpmath.polyroots).  Third independent route
(Stirling numbers of the 2nd kind for the falling-factorial basis).  Prints exact-ish values and the floored 3-digit
values to be used in the note (E1)."""
import json, sys, math
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40

def stirling2(k):
    S = [[0] * (k + 1) for _ in range(k + 1)]; S[0][0] = 1
    for a in range(1, k + 1):
        for b in range(1, a + 1):
            S[a][b] = b * S[a - 1][b] + S[a - 1][b - 1]
    return S

def ff_coeffs(mono):
    k = len(mono) - 1; S = stirling2(k); c = [Fr(0)] * (k + 1)
    for d, a in enumerate(mono):
        for i in range(d + 1):
            c[i] += a * S[d][i]
    return c

def gmax(c, a, b):
    pts = [mp.mpf(a.numerator) / a.denominator, mp.mpf(b.numerator) / b.denominator]
    der = [i * c[i] for i in range(1, len(c))]
    while der and der[-1] == 0: der.pop()
    if len(der) >= 2:
        coeffs = [mp.mpf(x.numerator) / x.denominator for x in reversed(der)]
        for r in mp.polyroots(coeffs, maxsteps=200, extraprec=200):
            if abs(mp.im(r)) < mp.mpf(10) ** -25 and pts[0] <= mp.re(r) <= pts[1]:
                pts.append(mp.re(r))
    val = lambda x: sum(mp.mpf(ci.numerator) / ci.denominator * x ** i for i, ci in enumerate(c))
    return max(val(x) for x in pts)

def run(C, base):
    d = json.load(open(f"{base}/j0_certificate_C{C}.json"))
    fam = [ff_coeffs([Fr(x) for x in f['mono']]) for f in d['family']]
    j0 = d['j0']; kap = None; P1 = None
    for cell in d['cells']:
        a, b = Fr(cell['a']), Fr(cell['b']); c = fam[cell['F']]
        mx = gmax(c, a, b)
        assert mx < 0, (C, a, b)
        m = -mx
        bb = mp.mpf(1001) / 1000 * (mp.mpf(b.numerator) / b.denominator)
        Psi = sum(abs(mp.mpf(c[i].numerator) / c[i].denominator) * 5 * (i + 4) * bb ** i for i in range(2, len(c)))
        Psip = sum(abs(mp.mpf(c[i].numerator) / c[i].denominator) * i * bb ** i for i in range(2, len(c)))
        if Psi > 0:
            kap = m / (2 * Psi) if kap is None else min(kap, m / (2 * Psi))
            P1 = 2 * Psip / m + 1 if P1 is None else max(P1, 2 * Psip / m + 1)
    return j0, kap, P1

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "../out"
    for C in range(4, 15):
        j0, kap, P1 = run(C, base)
        fl = math.floor(float(kap) * 10 ** (2 - math.floor(math.log10(float(kap))))) / 10 ** (2 - math.floor(math.log10(float(kap))))
        print(f"C={C:2d} j0={j0} kappa={mp.nstr(kap, 8)}  floor(3 sig. digits)={fl:.3g}  P1(pass K)={mp.nstr(P1, 8)}")
        sys.stdout.flush()
    k4 = 1.20e-3
    print(f"\nCorollary C example C=4, t=4, e=1 with kappa=1.20e-3: need sqrt(p) >= 256/kappa, i.e. p >= {(256/k4)**2:.6e}")
    print(f"Corollary C example with exact kappa(4): p >= {(256/float(run(4, base)[1]))**2:.6e}")
    L = 80; print(f"Theorem D-flat: log(20.2 e (9L/25+4)) at L=80 = {math.log(20.2*math.e*(9*L/25+4)):.3f} < 0.099L = {0.099*L:.2f}")
    print(f"Theorem D:      log(10.1 e (9L/25+4)) at L=80 = {math.log(10.1*math.e*(9*L/25+4)):.3f}")
