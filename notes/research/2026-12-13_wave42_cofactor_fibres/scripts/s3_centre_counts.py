"""S3 (W42): generic codimension of A2*-sufficient cofactor alignment at the C = 4 centre (HEURISTIC model counts).

Pencil profile per direction: v_n = x_n p lines of load n (n = 1..4), x1 = x3 + 2 x4 (from e = p; we use e = p+1,
w = 1, the window centre), sum x_n = 1.  f = v4, d = v2 + 2 v3, sigma = p - v1, xi = v3 + 2 v4.
Fibre degree g (0 <= g <= f), level D = e - 3g, h = e - 2g; A2* bound (Prop B) B(g) = (e-2g)(p+2g)/(sigma+2g).
A contradiction needs an aligned M' with |M'| = M > B(g), M <= N = p.  Cofactor degree u = f - g on every direction.

Codimensions (in powers of p) of "M' aligned":
  kappa_E = sum_{i=u+1}^{min(D, M-2)} (M - i - 1)           (level-wise, E_m uniform; Section 4)
  kappa_F = M g - g(g+3)/2 - M log_p C(f, g)                (divisor type: a dual curve L of degree g with
                                                             L(X,m) | Psi_m; F_m uniform; Section 5)
  lambda  = log_p C(N, M)                                   (choice of M' among N = p directions)
Margin = min(kappa_E, kappa_F) - lambda; > 0 means overdetermined (expected number of aligned M' -> 0).
  crude   = M d - D(D+3)/2 - M log_p C(D,u) - lambda     (rigorous first-moment exponent in the uniform-E model,
                                                             Prop O; no transversality assumption)
Cor T* (D = 0, exact-cube directions: x2 = x3 = 0) has kappa_E = 0 and is reported separately.
Also: the Prop E comparison for cofactor-free alignment (g = f): F-side count f M - f(f+3)/2 against the E-side
count d0 M - d0(d0+3)/2.  Output: data/s3_centre_counts.json."""
import json, os, math
from math import lgamma, log

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def lC(n, k):
    if k < 0 or k > n:
        return -math.inf
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


def kappaE(M, u, D):
    top = min(D, M - 2)
    return sum(M - i - 1 for i in range(u + 1, top + 1)) if top >= u + 1 else 0


def scan(p, step):
    e = p + 1; N = p; lp = log(p)
    res = dict(p=p, min_margin=None, argmin=None, cases=0, infeasible_B_ge_p=0, cor_tstar=[], gmin_over_p=[])
    best = None
    x4s = [i * step for i in range(0, int(0.34 / step) + 1)]
    for x4 in x4s:
        for x3 in [i * step for i in range(0, int(1 / step) + 1)]:
            x1 = x3 + 2 * x4
            x2 = 1 - x1 - x3 - x4
            if x2 < -1e-12 or x1 > 1:
                continue
            v1, v2, v3, v4 = (round(x * p) for x in (x1, x2, x3, x4))
            f = v4; sigma = p - v1; d = v2 + 2 * v3
            gfeas = None
            for g in range(0, f + 1):
                D = e - 3 * g; h = e - 2 * g
                if D < 0 or D > p - 2 or h > p - 2:
                    continue
                B = (e - 2 * g) * (p + 2 * g) / (sigma + 2 * g)
                M = math.floor(B) + 1
                if M > N:
                    res['infeasible_B_ge_p'] += 1
                    continue
                if gfeas is None:
                    gfeas = g
                u = f - g
                lam = lC(N, M) / lp
                if D == 0:
                    res['cor_tstar'].append(dict(x=(x1, x2, x3, x4), M=M, B=round(B, 1)))
                    continue
                kE = kappaE(M, u, D)
                kF = M * g - g * (g + 3) / 2 - M * lC(f, g) / lp
                mar = min(kE, kF) - lam
                dd = D - 3 * u
                crude = M * dd - D * (D + 3) / 2 - M * lC(D, u) / lp - lam   # rigorous first-moment exponent
                res['crude_pos'] = res.get('crude_pos', 0) + (crude > 0)
                if res.get('crude_min') is None or crude < res['crude_min'][0]:
                    res['crude_min'] = (round(crude, 1), dict(x=[round(t, 3) for t in (x1, x2, x3, x4)], g=g, D=D, u=u, M=M))
                res['cases'] += 1
                if best is None or mar < best[0]:
                    best = (mar, dict(x=[round(t, 3) for t in (x1, x2, x3, x4)], g=g, D=D, u=u, M=M, B=round(B, 1),
                                      kappaE=kE, kappaF=round(kF, 1), lam=round(lam, 1)))
            if gfeas is not None:
                res['gmin_over_p'].append((round(x3, 3), round(x4, 3), round(gfeas / p, 3), round(f / p, 3)))
    res['min_margin'] = round(best[0], 1) if best else None
    res['argmin'] = best[1] if best else None
    res['min_margin_over_p2'] = round(best[0] / p ** 2, 4) if best else None
    return res


def prop_e_compare(p):
    e = p + 1; M = math.ceil(5 * p / 9)
    out = []
    for d0 in (1, 2, 3, 5, 10, p // 10):
        if (e - d0) % 3:
            continue
        f = (e - d0) // 3
        out.append(dict(d0=d0, f=f, M=M, F_side=f * M - f * (f + 3) // 2, E_side=d0 * M - d0 * (d0 + 3) // 2,
                        true_levels=min(d0, f)))
    return out


def main():
    allr = {}
    for p, step in ((101, 0.01), (1009, 0.01), (10007, 0.02)):
        r = scan(p, step)
        r['prop_e'] = prop_e_compare(p)
        g = r.pop('gmin_over_p')
        r['gmin_over_p_sample'] = g[::max(1, len(g) // 12)]
        r['cor_tstar'] = r['cor_tstar'][:3]
        allr[p] = r
        print(p, 'cases', r['cases'], 'min margin', r['min_margin'], '(/p^2', r['min_margin_over_p2'], ')', r['argmin'])
        print('   rigorous crude exponent > 0 in', r.get('crude_pos'), 'of', r['cases'], '; min', r.get('crude_min'))
        print('   B(g) >= p (no contradiction possible):', r['infeasible_B_ge_p'], ' Cor T* cases:', r['cor_tstar'][:1])
        print('   g_min/p samples (x3, x4, gmin/p, f/p):', r['gmin_over_p_sample'])
        print('   Prop E compare:', r['prop_e'])
    json.dump(allr, open(os.path.join(OUT, 's3_centre_counts.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
