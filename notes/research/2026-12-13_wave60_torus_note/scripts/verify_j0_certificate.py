#!/usr/bin/env python3
"""Independent re-check of the j0(C) certificates written by j0_certificate.py.

Checks, in exact arithmetic (sympy), using code paths different from the generator:
 (1) every listed F is >= 0 at x = 1..C and has degree <= j0;
 (2) g_F(mu) = E_{Poisson(mu)} F(X) is computed from Newton forward differences
     (c_i = Delta^i F(0) / i!, g_F = sum c_i mu^i) -- not from Stirling numbers;
 (3) the cells are contiguous and cover [1, C] (pass K) and [1/2, C] (pass R);
 (4) on each cell [a, b]: g_F(a) < 0, g_F(b) < 0 and g_F has no real root in [a, b]
     (Sturm count, sympy count_roots);
 (5) the witness law at j0 - 1 is a probability vector on {1..C} with factorial moments
     exactly mu^i, i <= j0 - 1.
Usage: python3 verify_j0_certificate.py Cmin Cmax
"""
import sys, json
import sympy as sp

x, mu = sp.symbols('x mu')


def parse(sfr):
    a, b = sfr.split('/')
    return sp.Rational(int(a), int(b))


def gpoly(mono):
    F = sum(parse(c) * x ** k for k, c in enumerate(mono))
    deg = sp.Poly(F, x).degree()
    vals = [F.subs(x, k) for k in range(deg + 1)]
    # forward differences at 0
    c = []
    row = vals
    for i in range(deg + 1):
        c.append(row[0] / sp.factorial(i))
        row = [row[k + 1] - row[k] for k in range(len(row) - 1)]
    return F, sp.Poly(sum(ci * mu ** i for i, ci in enumerate(c)), mu), deg


def check_cells(C, j0, fam, cells, lo):
    polys = {}
    for idx in set(c['F'] for c in cells):
        F, g, deg = gpoly(fam[idx]['mono'])
        assert deg <= j0, ('degree', idx)
        assert all(F.subs(x, k) >= 0 for k in range(1, C + 1)), ('validity', idx)
        polys[idx] = g
    cs = sorted(cells, key=lambda c: parse(c['a']))
    assert parse(cs[0]['a']) <= lo and parse(cs[-1]['b']) >= C, 'ends'
    for c1, c2 in zip(cs[:-1], cs[1:]):
        assert parse(c1['b']) >= parse(c2['a']), 'gap'
    for c in cs:
        a, b, g = parse(c['a']), parse(c['b']), polys[c['F']]
        assert g.eval(a) < 0 and g.eval(b) < 0, 'sign'
        assert g.count_roots(a, b) == 0, 'root in cell'
    return len(cs), len(polys)


def main():
    Cmin, Cmax = int(sys.argv[1]), int(sys.argv[2])
    for C in range(Cmin, Cmax + 1):
        js = json.load(open('../out/j0_certificate_C%d.json' % C))
        j0 = js['j0']
        nK, fK = check_cells(C, j0, js['family'], js['cells'], 1)
        nR, fR = check_cells(C, j0, js['family_R'], js['cells_R'], sp.Rational(1, 2))
        w = js['witness']
        m = parse(w['mu']); law = [parse(u) for u in w['law']]
        assert all(u >= 0 for u in law) and sum(law) == 1 and 1 <= m <= C
        for i in range(1, j0):
            mom = sum(law[k - 1] * sp.ff(k, i) for k in range(1, C + 1))
            assert mom == m ** i, ('moment', i)
        print('C=%d: j0=%d VERIFIED. pass K: %d cells, %d distinct F; pass R: %d cells, %d distinct F; '
              'witness at j=%d: mu=%s' % (C, j0, nK, fK, nR, fR, j0 - 1, w['mu']), flush=True)


if __name__ == '__main__':
    main()
