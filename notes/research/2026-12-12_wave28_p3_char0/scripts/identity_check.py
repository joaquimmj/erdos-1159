# Check (1) cap/blocking, (2) the identity 2(t2+t3) = 5s-4q-4-(s-2q)^2 for cap-4 blocking sets,
# (3) Hirzebruch defect t2+3/4 t3 - s, (4) the real (Melchior) lower bound t2+t3 >= (C(s,2)-3)/7.
import sys
from common import load_sets, profile
rows = []
for lab, q, g, S in load_sets():
    pr = profile(g, S); s = len(S)
    cap = max(pr); blocking = pr.get(0, 0) == 0
    t = [pr.get(i, 0) for i in range(5)]
    if not blocking or cap > 4:
        print(lab, 'SKIP cap', cap, 'blocking', blocking); continue
    D = t[2] + t[3]
    ident = 5 * s - 4 * q - 4 - (s - 2 * q) ** 2
    assert 2 * D == ident, (lab, D, ident)
    hirz = t[2] + 0.75 * t[3] - s
    melch = (s * (s - 1) // 2 - 3) / 7
    rows.append((lab, q, s, t[1], t[2], t[3], t[4], D, round(D / s, 3), hirz, round(melch, 1), D < melch))
print('label q s t1 t2 t3 t4 t2+t3 (t2+t3)/s hirz_defect melchior_real_min violates_real')
for r in rows: print(*r)
print('sets checked:', len(rows), 'identity holds on all; all violate the real bound:', all(r[-1] for r in rows))
print('min Hirzebruch defect:', min(r[9] for r in rows), ' sets with negative defect:', sum(r[9] < 0 for r in rows))
