"""Closed-form thresholds at the window centre (no data): Theorem A2 (W37), A2* (centre-careful, this memo),
the universal ceiling |A|/C of Prop U, the Bezout h_need for all directions versus the dimension-count h_min,
and the generic aligned size with u <= 1 cofactors.  C = 4 and C = 5, s = centre ((C p + C + 1)/2 rounded),
w = 1 (most directions).  Writes ../data/s6_thresholds.json."""
import os, json, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def a2(p, e, k, d0):
    return (e + (k - 1) * d0) * (p + e) / (k * e - (k - 1) * d0)


def a2star(p, e, k, d0, rho=0.0):
    h = (e + (k - 1) * d0) / k
    return h * (p + e - h) / (e - rho)


def h_need(A, M, asum):
    # largest h with asum > max_z [h(A - z) + z M] = h*A - h*... ; z in [0,h], linear in z
    best = -1
    for h in range(0, A + 1):
        if asum > max(h * A, h * (A - h) + h * M):
            best = h
    return best


rows = []
for C in (4, 5):
    k = C - 1
    for p in (101, 1009, 10007):
        s = (C * p + C + 1) // 2; w = 1; e = s - w - p; A = s - w; M = p + 1 - w
        dbar = 4.5 if C == 4 else 0.8 * p  # mean defect degree used for sigma (C = 4: 3..6; C = 5: 0.7-0.9 p, W37)
        sigma = (e + (k - 1) * dbar) / k if C == 4 else e / k  # C = 5: the minimum e/k (most favourable case)
        asum = M * (e + sigma)
        hn = h_need(A, M, asum)
        nZ = M * sigma
        hgen = math.ceil((-3 + math.sqrt(1 + 8 * nZ)) / 2)
        r = dict(C=C, p=p, s=s, e=e, A=A, M=M,
                 A2_d0_0=round(a2(p, e, k, 0) / p, 4), A2star_d0_0=round(a2star(p, e, k, 0) / p, 4),
                 A2star_d0_10=round(a2star(p, e, k, 10, 5) / p, 4), A2star_slope=round((a2star(p, e, k, 101, 50) - a2star(p, e, k, 1, 0.5)) / 100, 3),
                 ceiling=round(A / C / p, 4), h_need=round(hn / p, 4), h_generic=round(hgen / p, 4))
        # generic aligned size with u<=1 cofactors (k = 3): params d0(d0+3)/2 + n1, conditions d0 n0 + (d0-1) n1
        if C == 4:
            worst = 0
            for d0 in range(3, (3 * (p - 2) - e) // 2 + 1):  # Theorem A2 needs h <= p - 2
                gen = d0 * (d0 + 3) / 2 / (d0 - 1)  # all directions u = 1 (best case for alignment)
                worst = max(worst, gen / a2star(p, e, k, d0))
            r['max_generic_over_A2star'] = round(worst, 4)
        rows.append(r)
        print(r)
json.dump(rows, open(os.path.join(OUT, 's6_thresholds.json'), 'w'), indent=1)
