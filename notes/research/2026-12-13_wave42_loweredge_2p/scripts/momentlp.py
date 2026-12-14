"""Moment LP at the lower edge: real t_1..t_C >= 0 with sum t_i = N, sum i t_i = b(p+1), sum i(i-1) t_i = b(b-1)
(B blocking, loads in [1,C]); optional Blokhuis-Brouwer row t_1 >= b(2p+1-b) (B minimal, b <= 2p).
Prints the smallest feasible b with and without the BB row, next to Blokhuis 3(p+1)/2 and 2p."""
from scipy.optimize import linprog
def feasible(p, C, b, bb):
    N = p*p + p + 1
    A_eq = [[1]*C, [i for i in range(1, C+1)], [i*(i-1) for i in range(1, C+1)]]
    b_eq = [N, b*(p+1), b*(b-1)]
    bounds = [(max(0, b*(2*p+1-b)) if (bb and i == 1) else 0, None) for i in range(1, C+1)]
    r = linprog([0]*C, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    return r.status == 0
for C in (4, 5, 6, 8):
    out = []
    for p in (17, 19, 29, 37, 61, 101, 211):
        m0 = next(b for b in range(p+1, 3*p) if feasible(p, C, b, False))
        m1 = next(b for b in range(p+1, 3*p) if feasible(p, C, b, True))
        out.append('p=%d: %d/%d (1.5p+1.5=%d, 2p=%d)' % (p, m0, m1, (3*(p+1))//2, 2*p))
    print('C=%d  min feasible b without/with BB row:  ' % C + '; '.join(out))
