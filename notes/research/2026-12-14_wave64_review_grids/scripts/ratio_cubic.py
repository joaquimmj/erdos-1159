"""Cycle product R of ratio_cycles.md (external notes, research/alteration,
bf806bc) on a non-dispersed test set: T = E(F_p) on a cubic (cap 3, all pairs
P != Q with third point distinct give a collinear triple).  The note claims that
R cannot be confined to a bounded list on a positive proportion of
five-alignment arrays, with no dispersion hypothesis.  Here every such array
closes (M = -U-V lies on the curve), so this is the most structured test case.
Output: distribution of R over sampled arrays.  NUMERICAL sanity test only."""
import random, sys
from collections import Counter
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from sts_checks import curve_points, ec_add

def lam(x, y, a, p):
    """l with V_x + l V_y proportional to V_a (affine lifts (.,.,1))."""
    # a = (x + l y)/(1+l)  ->  l = (x_c - a_c)/(a_c - y_c) in a coordinate where a != y
    for c in (0, 1):
        if (a[c]-y[c]) % p:
            return (x[c]-a[c])*pow(a[c]-y[c], -1, p) % p
    raise ValueError

def run(p, a, b, samples, rng):
    pts = [P for P in curve_points(a, b, p) if P is not None]
    neg = lambda P: (P[0], (-P[1]) % p)
    third = lambda P, Q: (lambda S: None if S is None else neg(S))(ec_add(P, Q, a, p))
    R = Counter()
    n = 0
    while n < samples:
        X, Y, Z, W = rng.sample(pts, 4)
        A, B, U, V = third(X, Y), third(Z, W), third(X, Z), third(Y, W)
        if None in (A, B, U, V) or len({X, Y, Z, W, A, B, U, V}) < 8:
            continue
        M = third(U, V)
        if M is None or M in (X, Y, Z, W, A, B, U, V):
            continue
        assert M == third(A, B)           # the grid closes on the cubic
        r = lam(X, Y, A, p)*lam(Y, W, V, p)*lam(W, Z, B, p)*lam(Z, X, U, p) % p
        R[r] += 1
        n += 1
    top = R.most_common(3)
    print(f"p={p} curve y^2=x^3+{a}x+{b} |E|={len(pts)+1}: {samples} closed arrays, {len(R)} distinct values of R "
          f"out of {p-1}; share of R=1: {R[1]/samples:.4f}; largest shares: {[(v, round(c/samples, 4)) for v, c in top]}; 1/(p-1)={1/(p-1):.4f}")

if __name__ == "__main__":
    rng = random.Random(64)
    for p, a, b in ((31, 1, 3), (43, 2, 5), (101, 1, 1), (211, 3, 7)):
        run(p, a, b, 40000, rng)
