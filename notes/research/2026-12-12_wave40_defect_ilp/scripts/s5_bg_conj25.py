"""Variant (4): Ball-Gacs Conjecture 2.5 for t = 4, 5.
BG (Europ. J. Combin. 30 (2009)): I(f) = min{i + j : sum_x x^j f(x)^i != 0, i >= 1}; Thm 2.4 (p prime): if
I(f) > (p-1-2eps)/t + t - 2 + eps (eps = 0 for I odd, 1 for I even) then every line meets the graph in <= t-1 or
>= I(f)+3-t points; Conj 2.5: under the same hypothesis the graph lies on a curve of degree t-1.
Tests: (a) f = x^3 over F_27 (the transversal of the q = 27 two-graph 54-set found in W37-recombine, I = 10), as a
characteristic control (BG is a prime-field statement); (b) at primes 11..31, every monomial x^a and every binomial
x^a + x^b (2 <= b < a <= p-2): whenever the t = 4 or t = 5 hypothesis holds, the least degree of a plane curve
through the p graph points, and the line-intersection spectrum.  Writes ../data/s5_bg_conj25.json."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import common
from s4_bezout_hmin import rank

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def I_of(Fd, f):
    q = Fd.q; best = None
    for tot in range(1, 2 * q):
        for i in range(1, tot + 1):
            j = tot - i
            if j > q - 1 or i > q - 1:
                continue
            sm = 0
            for x in range(q):
                sm = Fd.add[sm, Fd.mul[Fd.pw[x, j], Fd.pw[f[x], i]]]
            if sm:
                return tot
    return None


def hyp(q, I, t):
    eps = 1 if I % 2 == 0 else 0
    return I > (q - 1 - 2 * eps) / t + t - 2 + eps


def min_curve_deg(Fd, pts, dmax):
    for d in range(1, dmax + 1):
        mons = [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]
        M = np.array([[Fd.mul[Fd.pw[x, a], Fd.pw[y, b]] for a, b, c in mons] for x, y in pts], dtype=np.int64)
        if rank(Fd, M) < len(mons):
            return d
    return None


def line_spec(Fd, f):
    q = Fd.q; spec = {}
    for m in range(q):
        for c in range(q):
            k = sum(1 for x in range(q) if f[x] == Fd.add[Fd.mul[m, x], c])
            spec[k] = spec.get(k, 0) + 1
    spec[1] = spec.get(1, 0) + q  # vertical lines
    return dict(sorted(spec.items()))


out = {}
Fd = common.Fld(27)
f = [int(Fd.pw[x, 3]) for x in range(27)]
I = I_of(Fd, f)
pts = [(x, f[x]) for x in range(27)]
out['q27_x3'] = dict(I=I, hyp={t: hyp(27, I, t) for t in (3, 4, 5, 6, 7, 8)}, min_curve_degree=min_curve_deg(Fd, pts, 6),
                     line_spectrum=line_spec(Fd, f))
print('q27 x^3', out['q27_x3'], flush=True)
viol = []; tested = 0
for p in (11, 13, 17, 19, 23, 29, 31):
    Fd = common.Fld(p)
    fams = [(a,) for a in range(2, p - 1)] + [(a, b) for a in range(3, p - 1) for b in range(2, a)]
    for fam in fams:
        f = [sum(int(Fd.pw[x, a]) for a in fam) % p for x in range(p)]
        I = I_of(Fd, f)
        if I is None:
            continue
        for t in (4, 5):
            if hyp(p, I, t):
                tested += 1
                d = min_curve_deg(Fd, [(x, f[x]) for x in range(p)], t - 1)
                if d is None:
                    viol.append(dict(p=p, f=fam, I=I, t=t))
    print('p', p, 'tested so far', tested, 'violations', len(viol), flush=True)
out['primes'] = dict(tested_pairs=tested, violations=viol)
json.dump(out, open(os.path.join(OUT, 's5_bg_conj25.json'), 'w'), indent=1, default=int)
