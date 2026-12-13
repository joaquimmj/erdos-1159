"""Elementary part (moments + averaging + tangent-line bookkeeping) of the k >= 2 exclusion at 1 <= u <= 6
for arbitrary orders q (prime powers included). No Ball. Prints the (q, u, r) where k = 2 is NOT excluded."""
from deepen_fold_lemma import tl_ok
qs = [5, 7, 8, 9, 11, 13, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128, 243, 256, 343, 729]
for q in qs:
    N = q*q + q + 1; bad = []
    for u in range(1, 7):
        s = 2*q + u; T = s - q - 1; r = (-T) % 3
        F = 2*s*(q+1) - s*(s-1)//2 - 2*N; D = s*(s-1)//2 - s*(q+1) + N
        M = [t3 for t3 in range(0, F+1) if (D-t3) % 3 == 0 and D-t3 >= 0 and N - F - (D-t3)//3 >= 0]
        A = [t3 for t3 in M if 2*F*(q-1) - q*t3 >= (r+6)*(N-s)]
        TL = [t3 for t3 in A if tl_ok(q, u, s, F, t3, r, 2)]
        if TL: bad.append((u, r, TL))
    print(q, 'k=2 not excluded at (u, r, t3 list):', bad)

# Residual cases: apply the 2-secant line count (deepen.md, Lemma 1 step 3). On a 2-secant M = P1P2,
#   sum_{Q in M minus S} e_Q = 2 t2 + t3 + 2 - e_{P1} - e_{P2} >= (r+6)(q-1),
# and a point on a 2-secant has e_P >= 2. Light points (on a tangent) have e_P <= 5u-4-u^2-t3 (k = 2),
# heavy points have e_P = q+4-u. Kill if t2 > 0 and no admissible pair (e1, e2) exists.
print('after the 2-secant count:')
for q in qs:
    N = q*q + q + 1; bad = []
    for u in range(1, 7):
        s = 2*q + u; T = s - q - 1; r = (-T) % 3
        F = 2*s*(q+1) - s*(s-1)//2 - 2*N; D = s*(s-1)//2 - s*(q+1) + N
        M = [t3 for t3 in range(0, F+1) if (D-t3) % 3 == 0 and D-t3 >= 0 and N - F - (D-t3)//3 >= 0]
        A = [t3 for t3 in M if 2*F*(q-1) - q*t3 >= (r+6)*(N-s)]
        for t3 in [t for t in A if tl_ok(q, u, s, F, t, r, 2)]:
            t2 = F - t3; rho = (-(s-1)) % 3; H = q + 4 - u
            vals = [e for e in range(2, min(5*u-4-u*u-t3 + (6-r-6)*q, H-3) + 1) if e % 3 == rho] + [H]
            B2 = 2*t2 + t3 + 2 - (r+6)*(q-1)
            if t2 == 0 or any(a + b <= B2 for a in vals for b in vals): bad.append((u, r, t3))
    print(q, 'k=2 survives at (u, r, t3):', bad)
