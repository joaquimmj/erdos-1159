#!/usr/bin/env python3
"""Vertex/side check for generic-valid T from hst1d_search (H_{s,t}, S ∩ sides ⊂ vertices).
Loads: x = x1 z: sum_c #{y: y^s = c x1^t} + v[(0:1:0)];  y = alpha x: sum_c #{x: x^(s-t) = c alpha^-s} + v[(0:0:1)];
y = beta z: sum_c #{x: x^-t = c beta^-s} + v[(1:0:0)]; the three sides carry two vertices each.
Usage: hst1d_search p s t C k | python3 hst_vcheck.py p s t C   -> number of T with a valid vertex choice."""
import sys
p, s, t, C = map(int, sys.argv[1:5]); n = p - 1
def cnt_pow(e):
    # table: number of z in F_p^* with z^e = w
    tab = [0] * p
    for z in range(1, p): tab[pow(z, e % n, p)] += 1
    return tab
Ts, Tt, Tst = cnt_pow(s), cnt_pow(-t), cnt_pow(s - t)
ok = 0; tot = 0
for line in sys.stdin:
    T = [int(x) for x in line.split()]
    if not T: continue
    tot += 1
    # pencil at (0:1:0): lines x = x1 z
    A = [sum(Ts[c * pow(x1, t, p) % p] for c in T) for x1 in range(1, p)]
    B = [sum(Tst[c * pow(al, n - s % n, p) % p] for c in T) for al in range(1, p)]   # (0:0:1): y = alpha x
    Cc = [sum(Tt[c * pow(be, n - s % n, p) % p] for c in T) for be in range(1, p)]   # (1:0:0): y = beta z
    for v1 in (0, 1):            # (1:0:0)
        for v2 in (0, 1):        # (0:1:0)
            for v3 in (0, 1):    # (0:0:1)
                if not (1 <= v2 + v3 <= C and 1 <= v1 + v3 <= C and 1 <= v1 + v2 <= C): continue
                if all(1 <= a + v2 <= C for a in A) and all(1 <= b + v3 <= C for b in B) and all(1 <= c + v1 <= C for c in Cc):
                    ok += 1; print('VALID', T, (v1, v2, v3)); break
            else: continue
            break
        else: continue
        break
print(f'generic-valid T: {tot}; with a valid vertex choice: {ok}')
