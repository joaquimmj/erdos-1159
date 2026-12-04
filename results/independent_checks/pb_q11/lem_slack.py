# slack of the --lem constraints (Lemma P, Delta) on Klein's 21-set (non-vacuity check of test_opb.py's lem test)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../src")); sys.path.insert(0, ".")
from gen_cube import plane, cases
from test_cube import load
from gen_opb import build_opb, assignment
p, k, s, t4 = 11, 4, 21, 21
_, _, lo, hi = [c for c in cases(p) if c[:2] == (k, s)][0]
pts, idx, lines = plane(p)
S = set(load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../q11_cap4.txt"), p))  # Klein's set unnormalised: units of the normal form are violated, lem rows don't care
a = build_opb(p, k, s, lo, hi, ext=True, t4=t4, e2=True)
b = build_opb(p, k, s, lo, hi, ext=True, t4=t4, e2=True, lem=True)
val = assignment(b[0], b[1], b[4], S)
from collections import Counter
sl = Counter()
agg = [c for c in b[3][len(a[3]):] if len(c[0]) > 30]
print("aggregated Delta rows (lhs, rhs):", [(sum(cf * val[v] for cf, v in t), r) for t, op, r in agg if len(t) > 200])
for t, op, r in b[3][len(a[3]):]:
    lhs = sum(c * val[v] for c, v in t); sl[(len(t) > 3, lhs - r)] += 1
print(sorted(sl.items()))
