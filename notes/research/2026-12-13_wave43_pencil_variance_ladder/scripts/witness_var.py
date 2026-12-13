"""Minimum pencil variance V_P = sum_{L ni P}(n_L - mu_P)^2 over points P of the repo's known
(1..C)-sets (run from the repo root).  Same input files as wave 38 scripts/profiles.py."""
import json, os, sys
from fractions import Fraction
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import Plane
W19 = 'notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q%d.json'

def minvar(q, S, P):
    Ss = set(S)
    loads = [sum(1 for i in on if i in Ss) for on in P.L]
    best = None
    for i in range(P.N):
        ns = [loads[j] for j in P.through[i]]
        V = Fraction(sum(n * n for n in ns)) - Fraction(sum(ns) ** 2, q + 1)
        prof = tuple(Counter(ns).get(k, 0) for k in range(1, max(loads) + 1))
        if best is None or V < best[0]:
            best = (V, int(i in Ss), prof)
    return max(loads), len(S), best

def coords(path, P):
    return [P.point(tuple(int(t) for t in l.split()[:3])) for l in open(path) if l.strip() and not l.startswith('#')]

if __name__ == '__main__':
    for q in (7, 8, 9, 11, 16):
        P = Plane(q); sets = []
        if os.path.exists(W19 % q):
            sets += [('w19[%d]' % k, S) for k, S in enumerate(json.load(open(W19 % q)))]
        f = 'results/q%d_cap4.txt' % q
        if os.path.exists(f):
            sets.append((f, coords(f, P)))
        res = [(n,) + minvar(q, S, P) for n, S in sets]
        res = [r for r in res if r[1] == 4]
        if not res: print('q', q, 'no cap-4 witnesses'); continue
        m = min(r[3][0] for r in res)
        print('q=%d cap-4 witnesses=%d  min_P V_P over all = %s (%.3f); per-set minima: %s' % (
            q, len(res), m, float(m), sorted(Counter(str(r[3][0]) for r in res).items())))
        for r in res:
            if r[3][0] == m: print('   ', r[0], '|S|=%d' % r[2], 'sigma=%d profile=%s' % (r[3][1], r[3][2])); break
