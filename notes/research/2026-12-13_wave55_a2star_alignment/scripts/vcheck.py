"""Check: the cofactor-free aligned maximum of a line does not depend on the choice of V in S cap l
(alignment = the defect divisors lie on one dual curve of degree d0 avoiding l*, a projective statement)."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, a2core as A
bad = tot = 0
for f, q, C in [('q11_cap4.txt', 11, 4), ('q13_cap5.txt', 13, 5), ('q7_cap4.txt', 7, 4)]:
    F = A.Field(q); S = A.read_coords(os.path.join(A.REPO, 'results', f), F)
    for Lv in F.all_points():
        res = set()
        for sh in range(4):
            Sp = np.roll(S, sh * 3 + 1, axis=0)
            r = A.analyse_line(F, Sp, Lv, C)
            res.add((r['best']['size'] if r['best'] else 0, r['pure']))
        tot += 1; bad += len(res) > 1
print('lines', tot, 'V-dependent', bad)
