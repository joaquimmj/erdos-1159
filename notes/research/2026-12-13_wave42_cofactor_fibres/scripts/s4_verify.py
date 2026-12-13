"""S4 (W42): checks of Theorems R and F on the aligned sets found by the exact search (prime fields).

For each line and g >= 0 of the listed sets, take the maximal aligned M' (umax = 1, or 2 at p = 7) and its cofactors U_m.
 (a) Theorem R(b): the signed divisor F_m - U_m has power sums tau_j(m) = sum_{F_m} c^j - sum_{U_m} r^j (roots of U_m in
     the splitting field; computed by Newton from the coefficients of U_m) that agree on M' with a polynomial of
     degree <= j, for every j <= min(p-2, |M'|-2) (levels j > D are NOT imposed by the search, so this is a test).
 (b) Theorem F: if U_m | Psi_m for all m in M', the quotient L_m = Psi_m / U_m (degree g) has coefficients of
     X^{g-i} that agree on M' with polynomials of degree <= i (so the C-secant subsets L_m are fibres of a dual curve).
Output: data/s4_verify.json."""
import json, os, random
import ff
import s2_search as s2

OUT = os.path.join(ff.HERE, '..', 'data')


def fits_degree(F, xs, ys, deg):
    """do the points (xs, ys) lie on a polynomial of degree <= deg?"""
    if len(xs) <= deg + 1:
        return None
    vals = s2.lagrange_all(F, xs[:deg + 1], ys[:deg + 1], xs[deg + 1:])
    return vals == ys[deg + 1:]


def power_sums_from_coeffs(F, c, jmax):
    """power sums p_1..p_jmax of the roots of the monic polynomial with coefficients c = [1, c1, ..., cn]
    (c_i = coefficient of X^{n-i}, so e_i = (-1)^i c_i); Newton: p_j = sum_{i=1}^{j-1} (-1)^{i-1} e_i p_{j-i} + (-1)^{j-1} j e_j."""
    n = len(c) - 1
    e = [1] + [c[i] if i % 2 == 0 else F.N[c[i]] for i in range(1, n + 1)]
    ps = [0]
    for j in range(1, jmax + 1):
        s = 0
        for i in range(1, min(j - 1, n) + 1):
            t = F.M[e[i]][ps[j - i]]
            s = F.A[s][t] if i % 2 == 1 else F.S[s][t]
        if j <= n:
            t = F.M[F.of_int(j)][e[j]]
            s = F.A[s][t] if j % 2 == 1 else F.S[s][t]
        ps.append(s)
    return ps


def poly_div(F, B, A):
    """quotient of B by monic A (exact division assumed)."""
    B = list(B); da, db = len(A) - 1, len(B) - 1
    Q = []
    for i in range(db - da + 1):
        c = B[i]; Q.append(c)
        if c:
            for j in range(1, da + 1):
                B[i + j] = F.S[B[i + j]][F.M[c][A[j]]]
    return Q


def main():
    W = {lab: (q, S, C) for lab, q, S, C in ff.witnesses()}
    stats = dict(tauR_tests=0, tauR_fail=0, F_tests=0, F_fail=0, witnesses=0, divisor=0, rational=0, examples=[])
    for lab, umax in [('q7_cap4', 2), ('q7_cap4_k5_s17', 2), ('q11_cap4_Klein', 1), ('q13nm_arc28_4external', 1),
                      ('q13_cap5', 1), ('q17_nm_s36_seed1', 1)]:
        q, S, C = W[lab]; F = ff.Field(q); p = F.p; k = C - 1
        Uc = {}
        for l, V, w in ff.line_reps(q, S):
            P = ff.pencil(q, S, l, V, C); e = P['e']
            clean = [d for d in P['dirs'] if d['clean']]
            dd = [ff.defect_data(P, d) for d in clean]
            g = 0
            while e - k * g >= 0:
                D = e - k * g
                if D <= q - 2 and e - (k - 1) * g <= q - 2 and D <= 14:
                    el = [(d, x) for d, x in zip(clean, dd) if 0 <= x['fm'] - g <= umax]
                    if len(el) >= 3:
                        ms = [d['m'] for d, _ in el]; us = [x['fm'] - g for _, x in el]
                        cands = [s2.cand_list(F, x['E'], u, k, D, Uc) for (_, x), u in zip(el, us)]
                        size, wit, comp = s2.max_aligned(F, ms, cands, D, 10)
                        if size >= 3:
                            stats['witnesses'] += 1
                            xs = [ms[j] for j, _ in wit]
                            Us = [ff.all_monic(F, us[j])[ci] for j, ci in wit]
                            Psis = [ff.from_roots(F, el[j][1]['Fm']) for j, _ in wit]
                            # (a) power sums of F_m - U_m, all j up to min(p-2, |M'|-2)
                            jmax = min(p - 2, size - 2)
                            tau = []
                            for U, Ps in zip(Us, Psis):
                                a = power_sums_from_coeffs(F, Ps, jmax); b = power_sums_from_coeffs(F, U, jmax)
                                tau.append([F.S[x][y] for x, y in zip(a, b)])
                            for j in range(1, jmax + 1):
                                r = fits_degree(F, xs, [t[j] for t in tau], j)
                                if r is not None:
                                    stats['tauR_tests'] += 1; stats['tauR_fail'] += (not r)
                            # (b) divisor type
                            if all(s2.poly_divides(F, U, Ps) for U, Ps in zip(Us, Psis)):
                                stats['divisor'] += 1
                                Ls = [poly_div(F, Ps, U) for U, Ps in zip(Us, Psis)]
                                for i in range(1, g + 1):
                                    r = fits_degree(F, xs, [L[i] for L in Ls], i)
                                    if r is not None:
                                        stats['F_tests'] += 1; stats['F_fail'] += (not r)
                                if g >= 1 and size >= g + 3 and len(stats['examples']) < 6:
                                    stats['examples'].append(dict(set=lab, line=l, g=g, D=D, M=size,
                                                                  L_fibres=[[c for c in L] for L in Ls], ms=xs))
                            else:
                                stats['rational'] += 1
                    pass
                g += 1
        print(lab, {k_: v for k_, v in stats.items() if k_ != 'examples'}, flush=True)
    json.dump(stats, open(os.path.join(OUT, 's4_verify.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
