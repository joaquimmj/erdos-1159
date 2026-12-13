"""List all pencil profiles (sigma, a1..a4) at q = 11 with V < Vmax and s in the moment window, with their
Lemma-P partners (W45-vstar).  Exact rational arithmetic.  usage: rungs_q11.py [q] [Vmax]"""
import sys, math
from fractions import Fraction as Fr
from itertools import product
q = int(sys.argv[1]) if len(sys.argv) > 1 else 11
Vmax = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(3)
lo = (4 * q + 5 - math.sqrt(24 * q + 9)) / 2; hi = (4 * q + 5 + math.sqrt(24 * q + 9)) / 2
print(f"q={q} moment window s in [{lo:.3f}, {hi:.3f}]")
def win(s): return lo <= s <= hi
rows = []
for sg in (0, 1):
    for a in product(range(q + 2), repeat=4):
        if sum(a) != q + 1: continue
        T = sum((k + 1) * a[k] for k in range(4)); s = T - q * sg
        if s < 1 or not win(s): continue
        mu = Fr(T, q + 1)
        V = sum(a[k] * (k + 1 - mu) ** 2 for k in range(4))
        if V >= Vmax: continue
        if sg == 0 and a[3] == 0: part = (1, (0, a[0], a[1], a[2]), s + 1)
        elif sg == 1 and a[0] == 0: part = (0, (a[1], a[2], a[3], 0), s - 1)
        else: part = None
        pin = part is not None and win(part[2])
        b0 = (sg == 0 and a[1] >= q)   # >= q lines of load 2 through O not in S
        rows.append((V, sg, a, s, part, pin, b0))
for V, sg, a, s, part, pin, b0 in sorted(rows):
    print(f"V={str(V):6s} sigma={sg} a={a} s={s}  partner={part} {'in' if pin else ('OUT of window' if part else '-')}"
          f"{'  [B0]' if b0 else ''}{'  [partner B0]' if part and part[0]==0 and part[1][1]>=q else ''}")
