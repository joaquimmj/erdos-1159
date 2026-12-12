"""Frobenius moment certificates over F_r (r odd prime).  In F_r[x]/(x_i^2-x_i), k = sum x_i satisfies k^r = k (identity).
For C=2:  sum_L B_L = Q_q(k) := k(k-1)/2 - (q+1)k + N  is derived at degree 2.  If Q_q has no root in F_r then
1 = a(k) Q_q(k) + b(k)(k^r - k) with deg a <= r-1 gives an F_r-NS refutation of degree <= r+1.
Root-freeness depends only on q mod r:  disc(2Q) = 2 - (2q-1)^2 must be a non-square mod r.
Also prints which residues mod r contain orders of planes with known (1..4)-sets (3^h, 2, 4, 5, 7, 8, 11, 16; c = 3 at q = 2, 4 and c = 4 at q = 8) for the C=4 discussion."""
def has_root(q, r):
    N = q * q + q + 1
    return any((k * (k - 1) * pow(2, -1, r) - (q + 1) * k + N) % r == 0 for k in range(r))
for r in (3, 5, 7, 11, 13):
    good = [a for a in range(r) if not has_root(a, r)]
    sub3 = sorted({pow(3, h, r) for h in range(1, 2 * r)})
    known = sorted(set(sub3) | {x % r for x in (2, 4, 5, 7, 8, 11, 16)})
    print(f'r={r:2d}: C=2 Frobenius refutation (deg<=r+1) for q mod r in {good};  C=4-sat residues (3^h,2,4,5,7,8,11,16): {known};  open classes: {[a for a in range(r) if a not in known]}')
