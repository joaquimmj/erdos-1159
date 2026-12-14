"""Post-hoc (NOT pre-registered): is the small N3_rest excess of the A-sets explained by the one-point
distribution of the dual load? For every set in out/stats.jsonl whose file is available, compute
v = Var(h), kurtosis k4 = E f^4 / v^2 of f = h - mean(h) (dual chart z = 1, as gowers_engine),
and fit N3_rest ~ a_p + b * k4 by least squares on the U and K controls only (prime-wise intercept,
common slope); report the residual of every A-set.
usage: python3 n3_loadprofile.py STATS.jsonl CTRL_DIR_ROOT"""
import sys, os, json
import numpy as np
from pgcore import read_set, REPO
from gowers_engine import dual_load

HERE = os.path.dirname(os.path.abspath(__file__))
recs = [json.loads(l) for l in open(sys.argv[1])]
root = sys.argv[2]
rows = []
for r in recs:
    p = r['p']; tag = r['tag'].split('|')[0]
    if r['kind'] == 'A': f = os.path.join(HERE, '..', 'witnesses', tag + '.txt')
    elif r['kind'] in ('U', 'K'): f = os.path.join(root, 'ctrl_%d' % p, tag + '.txt')
    else: continue
    if not os.path.exists(f): continue
    h = dual_load(read_set(f, p), p).astype(float); g = h - h.mean(); v = (g ** 2).mean()
    rows.append((p, r['kind'], tag, r['N3rest'], (g ** 4).mean() / v ** 2, v))
P = sorted(set(x[0] for x in rows))
ctrl = [x for x in rows if x[1] in ('U', 'K')]
X = np.array([[1.0 if x[0] == q else 0.0 for q in P] + [x[4]] for x in ctrl]); y = np.array([x[3] for x in ctrl])
beta, *_ = np.linalg.lstsq(X, y, rcond=None)
res_c = y - X @ beta; sd = res_c.std(ddof=len(P) + 1)
print('common slope dN3rest/dk4 = %.4f, control residual sd = %.5f (n=%d)' % (beta[-1], sd, len(ctrl)))
print('| p | kind | set | N3_rest | k4 | Var(h) | residual | residual/sd |')
print('|---|---|---|---|---|---|---|---|')
zA = []
for x in rows:
    pred = beta[P.index(x[0])] + beta[-1] * x[4]; res = x[3] - pred
    if x[1] == 'A': zA.append(res / sd)
    print('| %d | %s | %s | %.4f | %.4f | %.3f | %+.5f | %+.2f |' % (x[0], x[1], x[2], x[3], x[4], x[5], res, res / sd))
print('A-sets: n=%d, median residual/sd = %+.2f, mean = %+.2f' % (len(zA), np.median(zA), np.mean(zA)))
