"""A3 companion: exhaustive scan of (V in S, l_inf through V) for the q = 27 cap-4 set (54 points) and, as a
prime control, for the q = 13 cap-5 witness and the p = 11 cap-4 Klein set: max I(f) over transversal graphs.
Writes ../data/a3_targeted.json."""
import os, sys, json, math
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
from a3_transversal_I import Field, coords, max_I

out = {}
for lab, q, S in common.witnesses(maxper=0):
    if lab not in ('q27_54set', 'q13_cap5', 'q11_cap4', 'q9_set0'):
        continue
    G = common.plane(q); Fd = Field(q); Sset = set(S)
    hist = defaultdict(int); best = []
    for V in S:
        for l in range(G.N):
            if not G.I[l, V]:
                continue
            chart = coords(G, l, V)
            opts = defaultdict(list)
            for i in S:
                if i == V:
                    continue
                c = chart(i)
                if c is not None:
                    opts[c[0]].append(c[1])
            if len(opts) < q:
                continue
            b, pr = max_I(Fd, opts, 2 * int(math.isqrt(q)) + 6)
            hist[b] += 1
            if b >= 4:
                best.append(dict(V=int(V), l=int(l), I=b, log10_transversals=round(math.log10(pr), 2)))
    out[lab] = dict(q=q, hist=dict(hist), high=best[:20], BG_threshold=round(2 * math.sqrt(q - 1) - 1.75, 2))
    print(lab, dict(sorted(hist.items())), 'examples', best[:3])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'a3_targeted.json'), 'w'), indent=1, default=int)
