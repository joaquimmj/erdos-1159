#!/usr/bin/env python3
"""Moment-LP supersaturation: min number of lines with load > C over load distributions (t_j) with
sum t_j = N, sum j t_j = s(q+1), sum j(j-1) t_j = s(s-1) (the two exact identities, valid in every
projective plane of order q).  Variant 'block' forces t_0 = 0.
Checks: (i) LP min = 0 iff s <= (C-1)(q+1)+1 (no blocking constraint); (ii) above the bound, with t = s - 1 - (C-1)(q+1):
the LP min of the NUMBER of overfull lines is s*t/((q+1)(q+1-C)) (support {0, C, q+1}: the overload sits
on one heavy line), while the LP min of the HYPERGRAPH count sum_L binom(x_L, C+1) is s*t/(C+1)
(support {0, C, C+1}); (iii) with t_0 = 0 the zero-overload window is the moment window (field-agnostic)."""
import numpy as np
from scipy.optimize import linprog


def lpmin(q, C, s, block=False, weight='count'):
    N = q * q + q + 1
    J = np.arange(q + 2)
    A = np.vstack([np.ones_like(J), J, J * (J - 1)]).astype(float)
    b = np.array([N, s * (q + 1), s * (s - 1)], dtype=float)
    from math import comb
    c = (J > C).astype(float) if weight == 'count' else np.array([comb(int(j), C + 1) for j in J], float)
    bounds = [(0, 0) if (block and j == 0) else (0, None) for j in J]
    r = linprog(c, A_eq=A, b_eq=b, bounds=bounds, method='highs')
    return r.fun if r.status == 0 else None


if __name__ == '__main__':
    for q in (7, 9, 11, 13, 17, 27, 101):
        for C in (3, 4, 5):
            thr = (C - 1) * (q + 1) + 1
            row = []
            ok = True
            for t in range(0, 6):
                s = thr + t
                v = lpmin(q, C, s)
                pred = s * t / ((q + 1) * (q + 1 - C))
                vb = lpmin(q, C, s, weight='binom')
                predb = s * t / (C + 1)
                row.append('%d:%.3f/%.3f,%.2f/%.2f' % (s, v, pred, vb, predb))
                ok &= abs(v - pred) < 1e-6 and abs(vb - predb) < 1e-6
            z = lpmin(q, C, thr)
            win = [s for s in range(1, C * q + 2) if (lambda v: v is not None and v < 1e-9)(lpmin(q, C, s, True))]
            print('q=%d C=%d arc-bound=%d LPmin@bound=%.3g closed-form-ok=%s | %s | blocking zero-window: %s' % (
                q, C, thr, z, ok, ' '.join(row[1:4]), (min(win), max(win)) if win else None))
