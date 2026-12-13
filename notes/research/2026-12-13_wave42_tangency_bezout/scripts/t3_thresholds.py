"""Thresholds for the tangency-weighted count at the C-window centre (exact arithmetic in floats).

(1) Weighted ceiling (Prop UT): contradiction needs |M'| > min_h max(h, h(|A|-h)/((C-1)h + tbar)),
    tbar = mean tangency excess per direction.  tbar = 0: |A|/C (W40 Prop U); tbar = h (one simple tangency at
    every secant point): |A|/(C+1).
(2) Weighted A2* for the A2 polynomial (C = 4, s = 2p+2, w = 1, e = p+1):
    |M'| <= h(p+e-h)/(e - rho - (k-1)u + tbar), h = (e + 2 d0)/3, rho = rho_bar.
(3) Dimension heuristic (general position): a d-dimensional kernel buys at most d - 1 independent tangency
    conditions, d = N(h) - |Z|; with |M'| = p directions, sigma = beta p secants per direction (a = e + sigma),
    the best weighted count is p(e + beta p) + gamma(N(h) - beta p^2), against h|A|; gamma = 1 (tangencies),
    gamma = C/2 = 2 (double points; already inside Prop U).  Reports max over admissible h < p of the margin / p^2.
"""
import math


def ceiling(Asz, C, tb_fn):
    best = None
    for h in range(1, Asz + 1):
        tb = tb_fn(h)
        v = max(h, h * (Asz - h) / ((C - 1) * h + tb))
        if best is None or v < best[0]:
            best = (v, h)
    return best


def a2w(p, d0, rho, tbar):
    e = p + 1; h = (e + 2 * d0) / 3
    return h * (p + e - h) / (e - rho + tbar)


if __name__ == '__main__':
    print('(1) weighted ceiling at the C = 4 centre, |A| = 2p+1')
    for p in (101, 1009, 10007):
        A = 2 * p + 1
        r0 = ceiling(A, 4, lambda h: 0)
        r1 = ceiling(A, 4, lambda h: min(1.5, h))  # simple contact: excess <= #secant roots <= h
        rh = ceiling(A, 4, lambda h: h)
        print(f'  p={p}: tbar=0 -> {r0[0]/p:.4f}p ; tbar=1.5 -> {r1[0]/p:.4f}p (shift {r0[0]-r1[0]:.2f}) ;'
              f' tbar=h -> {rh[0]/p:.4f}p ;  |A|/4={A/4/p:.4f}p, |A|/5={A/5/p:.4f}p')
    print('(2) weighted A2* (C = 4 centre)')
    for p in (101, 1009, 10007):
        h0 = (p + 1) / 3
        for d0, rho in ((0, 0), (10, 0), (10, 5)):
            base = a2w(p, d0, rho, 0)
            print(f'  p={p} d0={d0} rho={rho}: tbar=0 {base/p:.4f}p ; tbar=1.5 {a2w(p,d0,rho,1.5)/p:.4f}p '
                  f'(shift {base - a2w(p,d0,rho,1.5):.3f}) ; tbar=sigma(simple contact everywhere) '
                  f'{a2w(p,d0,rho,(p+1+2*d0)/3 - rho)/p:.4f}p')
    print('(3) dimension heuristic, C = 4 centre, |M\'| = p')
    for p in (101, 1009, 10007):
        A = 2 * p + 1; e = p + 1
        for beta in (1 / 3, 1 / 2, 2 / 3):
            Z = beta * p * p
            for gamma in (1, 2):
                best = -math.inf; hb = None
                for h in range(1, p):
                    N = (h + 1) * (h + 2) / 2
                    if N <= Z:
                        continue
                    margin = p * (e + beta * p) + gamma * (N - Z) - h * A
                    if margin > best:
                        best, hb = margin, h
                print(f'  p={p} beta={beta:.3f} gamma={gamma}: max margin/p^2 = {best/p/p:+.4f} at h={hb} '
                      f'(h_exist={math.sqrt(2*Z)/p:.3f}p); contradiction possible: {best > 0}')
