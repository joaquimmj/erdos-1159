"""Pencil load profiles of known (1..C)-sets: for every point P, the multiset of loads of
lines through P.  Reports points that are pencil-uniform (U3), U3 minus one line,
loads in {2,3} or {3,4}.  Run from the repo root.
Input sets: wave-19 JSON witness files (same point indexing as plane.py) and
results/q*_cap*.txt coordinate lists."""
import json, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import Plane

W19 = 'notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q%d.json'
W32 = 'notes/research/2026-12-12_wave32_mobius_helfgott/data/sets_q27.json'


def coords_file(path, P):
    S = []
    for line in open(path):
        if line.startswith('#') or not line.strip():
            continue
        v = tuple(int(t) for t in line.split()[:3])
        S.append(P.point(v))
    return S


def report(q, S, P, name):
    Ss = set(S)
    loads = [sum(1 for i in on if i in Ss) for on in P.L]
    C = max(loads)
    cnt = Counter()
    for i in range(P.N):
        pen = Counter(loads[j] for j in P.through[i])
        ks = set(pen)
        if ks == {3}:
            cnt['U3'] += 1
        elif pen.get(3, 0) == q:
            cnt['U3m1'] += 1
        if ks <= {2, 3}:
            cnt['U23'] += 1
        if ks <= {3, 4}:
            cnt['U34'] += 1
        # zero-variance profiles of any value
        if len(ks) == 1:
            cnt['uniform%d' % next(iter(ks))] += 1
    print('%s q=%d |S|=%d loads %d..%d  pencil-restricted points: %s' % (
        name, q, len(S), min(loads), C, dict(cnt) if cnt else '{}'))


if __name__ == '__main__':
    for q in (8, 9, 16):
        P = Plane(q)
        for k, S in enumerate(json.load(open(W19 % q))):
            report(q, S, P, 'W19 sets_q%d[%d]' % (q, k))
    P = Plane(27)
    for f in (W19 % 27, W32):
        for k, S in enumerate(json.load(open(f))):
            report(27, S, P, '%s[%d]' % (os.path.basename(os.path.dirname(f)), k))
    for q, f in ((7, 'results/q7_cap4.txt'), (11, 'results/q11_cap4.txt'),
                 (13, 'results/q13_cap5.txt'), (17, 'results/q17_cap5.txt'), (19, 'results/q19_cap5.txt')):
        if os.path.exists(f):
            P = Plane(q)
            report(q, coords_file(f, P), P, f)
