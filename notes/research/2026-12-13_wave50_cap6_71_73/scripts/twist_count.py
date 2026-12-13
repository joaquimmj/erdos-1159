#!/usr/bin/env python3
"""Check of Lemma TF (memo §2): for mu_d < F_{p^2}^*, the extensions mu_d u zeta*mu_d*Frob up to conjugation by
F_{p^2}^* number h*gcd(d,p+1)/d, h = gcd(d,p-1).  Compares the formula with the enumeration in families.enum_gl2t
(e mod gcd(n/d, p-1) with e(p+1) = 0 mod n/d), for all d | p^2-1 with h <= 6, d/h <= 6, p prime in 11..113."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import gcd
import families as FM
bad = 0; n_checked = 0
for p in range(11, 114):
    if any(p % r == 0 for r in range(2, p)): continue
    specs = FM.enum_gl2t(p, 6)
    cnt = {}
    for s in specs:
        _, d, e = s.split(':')
        if int(e) >= 0: cnt[int(d)] = cnt.get(int(d), 0) + 1
    for d, c in cnt.items():
        h = gcd(d, p - 1); f = h * gcd(d, p + 1) // d
        n_checked += 1
        if f != c: bad += 1; print('MISMATCH', p, d, c, f)
print('checked', n_checked, 'mismatches', bad)
