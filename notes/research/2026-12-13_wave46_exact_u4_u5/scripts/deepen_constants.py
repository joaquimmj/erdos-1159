"""deepen_constants.py -- the analytic constants of Theorem B (deepen.md Section 3) and the
resulting rho_d bounds for the q = 3^r two-graph family (Section 4), compared with the
memo.md constant K_d = 3^{d-1}/2 + 2^{d-1} + 10^{2^{d-1}} (a q^{-1} bound).

  B_t = delta^t * t * h,  t = 2^{d-2}
  K'_d = (B_t + w)^2 + D_{d-2}(h_{d-2} + B_t + w) + C(h_{d-2}, 2),
  p odd: h_j = (3^j - 1)/2, D_j = j;   p = 2: h_j = D_j = 2^j - 1
  ||g||_{U^d}^{2^d} <= K'_d / q^2.
Optional argument: the file data/deepen_moments_out.txt, to add the computer-assisted rows.
"""
import math, re, sys


def Kprime(d, delta, h, w=0, p=3):
    t = 2 ** (d - 2)
    B = delta ** t * t * h
    if p == 2:
        hj = 2 ** (d - 2) - 1; D = hj
    else:
        hj = (3 ** (d - 2) - 1) // 2; D = d - 2
    return (B + w) ** 2 + D * (hj + B + w) + math.comb(hj, 2), B


def v_twograph(q):
    Eh = 2 - 1 / q
    Eh2 = ((q - 1) * (6 * q - 7) + 4 * q - 3) / q ** 2
    return Eh2 - Eh ** 2


def rho_bound(phase16, q, d):
    """||f|| <= 2||g|| + ||1[b=0]-1/q|| ; f = g + conj(g) + 1/q - 1[b=0], g = 1[m!=0] omega^P."""
    g = phase16 ** (1 / 2 ** d)
    return (2 * g + q ** (-(d + 1) / 2 ** d) + 1 / q) / math.sqrt(v_twograph(q))


if __name__ == "__main__":
    print("Analytic constants (w = 0):")
    fams = [("two-graph (M^4 mu^2 = 1)", 4, 0.5, 3), ("S_A, Q=3 per graph", 2, 0.5, 3), ("S_A, Q=5", 4, 0.25, 5),
            ("S_A, Q=9", 8, 1 / 8, 3), ("S_A, Q=4 (p=2)", 3, 1 / 3, 2), ("trace triple (M = c/mu)", 1, 1.0, 2)]
    for name, delta, h, p in fams:
        row = []
        for d in (2, 3, 4, 5):
            if d == 2:
                B = delta * 1 * h
                K = B ** 2
            else:
                K, B = Kprime(d, delta, h, p=p)
            row.append(f"d={d}: B={B:g}, K'={K:.6g}")
        print(f"  {name:28s} " + " | ".join(row))
    print("\nmemo.md K_d (q^-1 bound): " + ", ".join(f"d={d}: {3**(d-1)/2 + 2**(d-1) + 10**(2**(d-1)):.4g}" for d in (3, 4, 5)))
    print("\nTwo-graph, analytic bounds:  (phase bound = K'/q^2;  rho_d(f) bound)")
    K3, _ = Kprime(3, 4, 0.5)
    K4, _ = Kprime(4, 4, 0.5)
    for r in (5, 7, 9, 11, 13, 15):
        q = 3 ** r
        p3, p4 = min(1.0, K3 / q ** 2), min(1.0, K4 / q ** 2)
        print(f"  q=3^{r:<2d} v={v_twograph(q):.6f}  U3: {p3:.3e} -> rho3<={rho_bound(p3, q, 3):.3f}   "
              f"U4: {p4:.3e} -> rho4<={rho_bound(p4, q, 4):.3f}")
    if len(sys.argv) > 1:
        print("\nTwo-graph, computer-assisted bounds (variant B, data file):")
        txt = open(sys.argv[1]).read()
        for m in re.finditer(r"q=(\d+) d=(\d) variant=B .*?bound q\^2\*\|\|g\|\|_U\d\^\d+ <= ([\d.]+)", txt):
            q, d, c = int(m.group(1)), int(m.group(2)), float(m.group(3))
            ph = c / q ** 2
            print(f"  q={q:7d} d={d}: q^2*bound = {c:9.4f}  ||g||_U{d} <= {ph ** (1 / 2 ** d):.4f}  rho_{d}(f) <= {rho_bound(ph, q, d):.4f}")
