"""For sampled core constraints of a proof: is the constraint implied by the LP relaxation of the
base formula (line rows, 0<=x<=1, symmetry-breaking units)?  min of LHS over the LP vs rhs.
usage: python3 lpcheck.py base.opb sample.json"""
import sys, json
import numpy as np
from scipy.optimize import linprog
base_fn, samp_fn = sys.argv[1], sys.argv[2]
A, b = [], []
N = None
with open(base_fn) as f:
    for line in f:
        if line.startswith("*"):
            N = int(line.split()[2]); continue
        t = line.replace(";", "").split()
        row = np.zeros(N)
        i = 0
        while t[i] != ">=":
            row[int(t[i + 1][1:]) - 1] += int(t[i]); i += 2
        A.append(-row); b.append(-int(t[i + 1]))
A = np.array(A); b = np.array(b)
samp = json.load(open(samp_fn))
implied = 0; cut = 0; gaps = []
by_depth = {}
for terms, rhs, dep, kind in samp:
    c = np.zeros(N); const = 0
    for l, a in terms:
        if l[0] == "~":
            c[int(l[2:]) - 1] -= a; const += a
        else:
            c[int(l[1:]) - 1] += a
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(0, 1)] * N, method="highs")
    m = r.fun + const
    ok = m >= rhs - 1e-7
    implied += ok; cut += (not ok)
    gaps.append(rhs - m)
    by_depth.setdefault(min(dep, 10), [0, 0])[0 if ok else 1] += 1
print(json.dumps(dict(sampled=len(samp), lp_implied=int(implied), not_lp_implied=int(cut),
                      max_gap=float(max(gaps)), by_depth_capped10={k: v for k, v in sorted(by_depth.items())})))
