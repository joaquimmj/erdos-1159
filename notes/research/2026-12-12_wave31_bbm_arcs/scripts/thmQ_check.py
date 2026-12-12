"""Check of the key step of Theorem Q (prime p): with D a set of (d,r)-pure
slopes, J = min(|D|(+1 if vertical pure), p-1), M = (N_aff - r p)/d, Psi_m the
degree-M polynomial built from e_1..e_M of the virtual power sums, and
A_m(T) = sum_c g(c) prod_{c' != c}(T - c'), g = load - r, the polynomial
Q_m = A_m Psi_m - d Psi_m' (T^p - T) has degree <= p + M - J - 1 for EVERY slope
m, and Q_m(c) = -g(c) Psi_m(c) on F_p.
Usage: python3 thmQ_check.py q C file d r line"""
import sys
import flint
from plane import Plane
from census import load_set
from formal_root import to_affine, pure_slopes, e_seq

q, C, path, d, r, line = (int(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
                          int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
p = q
P = Plane(q)
S = load_set(path, P, False)
aff, inf = to_affine(P, S, line)
D = pure_slopes(aff, inf, p, d, r)
N = len(aff)
M = (N - r * p) // d
assert (N - r * p) % d == 0
J = min(len(D), p - 1)
T = flint.nmod_poly([0, 1], p)
TpT = T ** p - T
worst = -1
for m in range(p):
    cnt = [0] * p
    for a, b in aff:
        cnt[(b - m * a) % p] += 1
    g = [(c - r) % p for c in cnt]
    A = flint.nmod_poly([0], p)
    for c in range(p):
        if g[c]:
            A += g[c] * (TpT // (T - c))
    e = e_seq(aff, p, d, m, M)
    Psi = flint.nmod_poly([((-1) ** (M - i)) * e[M - i] % p for i in range(M + 1)], p)  # T^M - e1 T^{M-1} + ...
    Q = A * Psi - d * Psi.derivative() * TpT
    ok_vals = all(int(Q(c)) % p == (-g[c] * int(Psi(c))) % p for c in range(p))
    worst = max(worst, Q.degree())
    print(f"m={m:2d} in D={m in D} deg Q={Q.degree():3d} (bound {p + M - J - 1})  Q(c)=-g(c)Psi(c): {ok_vals}")
print(f"N_aff={N} M={M} |D|={len(D)} J={J}: max deg Q = {worst}, bound = {p + M - J - 1}")
