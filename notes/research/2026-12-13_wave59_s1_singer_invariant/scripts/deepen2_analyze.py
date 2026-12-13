"""Normalise the window deviations by the Poisson sampling scale (deepen2 §5).
z_j = D_j / sqrt(Var_Pois[(X)_j](mu)/m): if the m coset loads behaved like independent Poisson(mu)
variables, z_j would be O(1). For k = 2 the max over the m - 1 shifts h is compared with sqrt(2 log m)."""
import sys, math
from math import comb, factorial


def var_ff(mu, j):
    e2 = sum(comb(j, i) ** 2 * factorial(i) * mu ** (2 * j - i) for i in range(j + 1))
    return e2 - mu ** (2 * j)


rows = []
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line[0].isdigit():
            continue
        a = line.replace("|", " ").split()
        p, m, d, mu1, D3, D4 = int(a[0]), int(a[1]), int(a[2]), float(a[3]), float(a[4]), float(a[5])
        mu2, mD3, mD4 = float(a[8]), float(a[9]), float(a[10])
        z3 = D3 / math.sqrt(var_ff(mu1, 3) / m)
        z4 = D4 / math.sqrt(var_ff(mu1, 4) / m)
        w3 = mD3 / math.sqrt(var_ff(mu2, 3) / m) / math.sqrt(2 * math.log(m))
        w4 = mD4 / math.sqrt(var_ff(mu2, 4) / m) / math.sqrt(2 * math.log(m))
        rows.append((p, m, mu1, D3, z3, z4, w3, w4))
print("p m mu1 D3 | z3 z4 (k=1) | max-z/sqrt(2 log m) for k=2: j=3 j=4")
for r in rows:
    print(f"{r[0]} {r[1]} {r[2]:.3f} {r[3]:+.4f} | {r[4]:+.2f} {r[5]:+.2f} | {r[6]:.2f} {r[7]:.2f}")
import statistics as st
for lo, hi in [(100, 1000), (1000, 5000), (5000, 20000), (20000, 10 ** 6)]:
    sel = [r for r in rows if lo <= r[0] < hi]
    if not sel:
        continue
    print(f"p in [{lo},{hi}): n={len(sel)}  rms z3={math.sqrt(st.mean(r[4]**2 for r in sel)):.2f}  "
          f"max|z3|={max(abs(r[4]) for r in sel):.2f}  rms z4={math.sqrt(st.mean(r[5]**2 for r in sel)):.2f}  "
          f"max k=2 ratio j3={max(r[6] for r in sel):.2f} j4={max(r[7] for r in sel):.2f}  "
          f"max|D3| (mu1<=2.5)={max([abs(r[3]) for r in sel if r[2] <= 2.5] or [0]):.4f}")
