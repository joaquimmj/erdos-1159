"""Re-analysis of the W5 table med_all.txt (97 annealed near-STS, p = 11..31):
does the normalised closure rate m*kappa of NON-medial sets increase as the near-Steiner
defect D/m decreases?  (If 'incidence constraints force grids', it should.)
Sets with kappa > 0.35 (cubic or cubic-plus-one, see W5) are reported separately."""
import re
import numpy as np

FN = '/home/user/erdos-1159/notes/research/2026-12-10_wave5_sdp_medial/W5-medial/med_all.txt'
rows = []
for line in open(FN):
    m = re.search(r'p=(\d+) m=(\d+) D=(\d+) .*medial=(\d+)/(\d+)', line)
    if not m:
        continue
    p, n, D, med, tot = map(int, m.groups())
    if tot == 0:
        continue
    rows.append((p, n, D, med / tot))
rows = np.array(rows, dtype=float)
medial = rows[:, 3] > 0.35
nm = rows[~medial]
print(f"sets: {len(rows)}; medial (kappa>0.35): {medial.sum()}; non-medial: {len(nm)}")
x = nm[:, 2] / nm[:, 1]            # D/m
y = nm[:, 1] * nm[:, 3]            # m*kappa
print(f"non-medial: D/m range {x.min():.2f}..{x.max():.2f}, m*kappa mean {y.mean():.2f} sd {y.std():.2f}")
print(f"Pearson corr(D/m, m*kappa) = {np.corrcoef(x, y)[0,1]:.3f}  (negative would support 'lower defect => more closure')")
for lo, hi in [(0, 1.5), (1.5, 2.5), (2.5, 3.5), (3.5, 10)]:
    s = (x >= lo) & (x < hi)
    if s.any():
        print(f"  D/m in [{lo},{hi}): {s.sum():3d} sets, m*kappa mean {y[s].mean():.2f}")
for p in sorted(set(nm[:, 0])):
    s = nm[:, 0] == p
    print(f"  p={int(p)}: {s.sum()} non-medial, mean m*kappa {y[s].mean():.2f}, mean D/m {x[s].mean():.2f}")
mm = rows[medial]
print("medial sets D/m:", np.round(mm[:, 2] / mm[:, 1], 2).tolist())
