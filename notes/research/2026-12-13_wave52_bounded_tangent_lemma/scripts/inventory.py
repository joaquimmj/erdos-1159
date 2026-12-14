"""Discover stored prime witnesses ((1..C)-sets in PG(2,p), p prime), verify them, and keep
at most MAXPER per prime (smallest and largest size, then others).  Writes ../out/inventory.txt
(one line per kept set: p C |S| relative-path).  Read-only on the repo."""
import glob
import os
import re
import sys

from pgs import *

MAXPER = int(sys.argv[1]) if len(sys.argv) > 1 else 2
pats = ['notes/research/*/witnesses/*.txt', 'notes/research/*/out/witnesses/*.txt',
        'notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/*.txt',
        'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/*_1.txt',
        'results/q*_cap*.txt', 'drafts/barriers_note/witnesses/*.txt']
files = []
for pt in pats:
    files += sorted(glob.glob(os.path.join(REPO, pt)))


def guess_p(name):
    for rx in [r'PG2_(\d+)_', r'(?:^|_)p(\d+)', r'^q(\d+)_', r'_q(\d+)', r'^p(\d+)']:
        m = re.search(rx, name)
        if m:
            return int(m.group(1))
    return None


found = {}
for f in files:
    name = os.path.basename(f)
    p = guess_p(name)
    if p is None or not is_prime(p) or p < 7:
        continue
    S = read_set(f, p)
    if not S or len(S) < p:
        continue
    pl = Plane(p)
    L = pl.loads(S)
    if L.min() < 1:
        continue
    C = int(L.max())
    if C > 12:
        continue
    found.setdefault(p, []).append((len(S), C, os.path.relpath(f, REPO)))
out = open(os.path.join(HERE, '..', 'out', 'inventory.txt'), 'w')
for p in sorted(found):
    L = sorted(set(found[p]))
    keep = [L[0]] + ([L[-1]] if len(L) > 1 else [])
    for x in L[1:-1]:
        if len(keep) >= MAXPER:
            break
        keep.append(x)
    for s, C, f in keep[:MAXPER]:
        out.write('%d %d %d %s\n' % (p, C, s, f))
out.close()
print(sum(len(v) for v in found.values()), 'valid sets at', len(found), 'primes')
