"""Sanity test of memo Prop. 2.2 / 2.3: let S be an m-fold blocking set of PG(2,q) (every line has >= m
points), s = |S|, D = s - m q = a(q-1) + b with 0 <= b < q-1, a <= 2.  For every line N, the number of
m-secants all of whose points of S lie off N is 0 or at least  (q-b) q^(2-a) / (q-1)  (Reed-Muller bound).
Annealing over m-fold blocking s-sets minimising the number of m-secants; reports the smallest positive
off-N count seen, the bound, and the number of violations (must be 0).

usage: python3 -B few_tangents_search.py p r s [steps] [seed] [m]
"""
import sys, json, math, os
import numpy as np
import tfield as T

p, r, s = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
m = int(sys.argv[6]) if len(sys.argv) > 6 else 1
F = T.GF(p, r); q = F.q; N = q * q + q + 1
rng = np.random.default_rng(seed)
AP = T.all_points(F)
inc = T.points_on(F, AP)                 # lines through point i  (= points on line i)
D = s - m * q
assert 0 <= D <= 3 * (q - 1) - 1
a_, b_ = divmod(D, q - 1)
bound = math.ceil((q - b_) * q ** (2 - a_) / (q - 1))
S = rng.choice(N, s, replace=False)
inS = np.zeros(N, dtype=bool); inS[S] = True
ld = np.zeros(N, dtype=np.int64)
for x in S:
    ld[inc[x]] += 1
def cost():
    return 50 * int(np.maximum(m - ld, 0).sum()) + int((ld == m).sum())
cur = cost()
best = None; viol = 0; seen = {}
Tm = 2.0
for it in range(steps):
    x = int(rng.choice(np.nonzero(inS)[0])); y = int(rng.choice(np.nonzero(~inS)[0]))
    ld[inc[x]] -= 1; ld[inc[y]] += 1
    nxt = cost()
    if nxt <= cur or rng.random() < math.exp((cur - nxt) / Tm):
        inS[x] = False; inS[y] = True; cur = nxt
        if ld.min() >= m:
            t1 = int((ld == m).sum())
            seen[t1] = seen.get(t1, 0) + 1
            if t1 > 0:
                # off-N counts: tangents with contact point not on N, for all lines N
                tan = np.nonzero(ld == m)[0]
                off = np.zeros(N, dtype=np.int64)
                for l in tan:
                    pts = [z for z in inc[l] if inS[z]]
                    bad = np.zeros(N, dtype=bool)
                    for z in pts:
                        bad[inc[z]] = True       # lines N through a point of S on l
                    off += ~bad
                mo = int(off[off > 0].min())
                if best is None or mo < best:
                    best = mo
                if mo < bound:
                    viol += 1
    else:
        ld[inc[x]] += 1; ld[inc[y]] -= 1
    Tm = max(0.3, Tm * 0.99998)
out = dict(q=q, m=m, s=s, bound=bound, steps=steps, min_positive_offN=best, violations=viol,
           smallest_t1_seen=sorted(seen)[:4], next_fold_found=(0 in seen))
os.makedirs('out', exist_ok=True)
open('out/few_tangents_search.jsonl', 'a').write(json.dumps(out) + '\n')
print(json.dumps(out))
