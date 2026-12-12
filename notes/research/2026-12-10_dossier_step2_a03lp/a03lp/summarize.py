import re, glob, math
sys_path = 'scratch/dos/a03lp'
import sys; sys.path.insert(0, sys_path)
from lp import window
base = {}; pairs = {}
for f in ['base.log', 'base2.log', 'base3.log', 'base1.log']:
    try:
        for l in open(f):
            m = re.match(r'(\d+) window (\d+) (\d+) .*infeas s: \[(.*)\]', l)
            if m: base[int(m.group(1))] = set(int(v) for v in m.group(4).split(',') if v.strip())
    except FileNotFoundError: pass
for f in sorted(glob.glob('pairs*.log')):
    for l in open(f):
        m = re.match(r'(\d+) window (\d+) (\d+) .*infeasible s \[(.*)\]', l)
        if m: pairs[int(m.group(1))] = set(int(v) for v in m.group(4).split(',') if v.strip())
ip = lambda n: n > 1 and all(n % d for d in range(2, int(n**.5) + 1))
def rng(W, inf):
    fs = [s for s in W if s not in inf]
    return (min(fs), max(fs)) if fs else None
print('q prime W  base-feas-range  base-holes  LP2-feas-range  LP2-holes')
for q in sorted(set(base) | set(pairs)):
    W = window(q)
    out = [q, 'p' if ip(q) else ' ', (W[0], W[-1])]
    for d in (base, pairs):
        if q in d:
            r = rng(W, d[q]); holes = [s for s in d[q] if r and r[0] < s < r[1]]
            out += [r, holes]
        else: out += ['-', '']
    print(*out)
print('any q with base LP infeasible for all s:', [q for q in base if rng(window(q), base[q]) is None])
print('any q with LP2 infeasible for all s:', [q for q in pairs if rng(window(q), pairs[q]) is None])
