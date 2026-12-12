"""For each C and p: at the window centre, every applicable Ball row (W, t_W) of moment_lp.py and the
exact minimum over moment-feasible t of the excess |U_W| - t_W (p+1) (in units of p and p^2).
A row can cut only if this minimum is < (p+1)/2 (Ball) or < the excess of the best line-free t_W-fold set
that exists in PG(2,p) (for any true theorem of this shape)."""
import sys
from fractions import Fraction as Fr
from moment_lp import axioms, lp, window

for C in (4, 5, 6, 7, 8):
    for p in (101, 1009):
        win = window(C, p); lo, hi = win[0], win[-1]
        for s in sorted({(lo + hi) // 2, (lo + hi) // 2 + (hi - lo) // 4, max((lo + hi) // 2 - (hi - lo) // 4, 3 * (p + 1) // 2 + 1)}):
            rows = axioms(C, p, s)
            out = []
            for W, tW in rows:
                st, mn, _, _ = lp(C, p, s, use_ball=False, objective={j: 1 for j in W}, sense=1)
                ex = mn - tW * (p + 1)
                out.append(f'W={W} t={tW} minE={float(ex)/p:.2f}p={float(ex)/p**2:.4f}p^2')
            print(f'C={C} p={p} s={s} ({s/p:.3f}p): ' + ('; '.join(out) if out else 'no applicable row'))
            sys.stdout.flush()
