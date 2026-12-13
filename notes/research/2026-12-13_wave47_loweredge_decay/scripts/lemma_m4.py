"""Lemma M4 (elementary): a (1..4)-set S in a projective plane of order n, s = |S|, has
D := sum_L (4-x_L)(x_L-1) = 4s(n+1) - s(s-1) - 4(n^2+n+1) >= 0, exactly D/2 lines of load 2 or 3, and
sum_{L ∋ P}(x_L - 1) = s-1 for P in S.  A point of S on no 2-/3-line has s-1 = 3*(number of 4-lines), so if
s != 1 (mod 3) every point of S is on a 2-/3-line, whence s <= 3*D/2.  Prints the (n, s) cases it closes."""
import sys
def closes(n, s):
    N = n*n + n + 1; D = 4*s*(n+1) - s*(s-1) - 4*N
    if D < 0: return 'moment (D<0)'
    if D % 2: return 'parity (D odd)'
    if s % 3 != 1 and s > 3*D//2: return f'M4 (s={s} > 3D/2={3*D//2})'
    return None
for n, lo, hi in [(17, 27, 32), (19, 30, 32), (23, 36, 46), (29, 45, 58)]:
    print(n, {s: closes(n, s) for s in range(lo, hi+1)})
