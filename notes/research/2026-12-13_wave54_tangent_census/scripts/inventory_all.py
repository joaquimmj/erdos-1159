"""All stored valid prime witnesses ((1..C)-sets in PG(2,p), p prime >= 7, C <= 12, |S| >= p), same
discovery rules as wave 52 inventory.py but WITHOUT the 2-per-prime cap.  Also records a content hash
(sorted normalised point list) so exact duplicates stored in several places can be collapsed, and a
family label guessed from the path.  Writes ../out/inventory_all.txt:  p C |S| hash family relpath
Read-only on the repo.  Usage (from scripts/): python3 inventory_all.py"""
import glob
import hashlib
import os
import re

from pgs import *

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


def family(rel):
    n = rel.lower()
    for key in ['singer', 'krmu', 'kr3', 'kr_3', 'kr2', 'kr', 'mixed', 'torus', 'icosa', 'hesse', 'klein',
                'signed', 'cap5', 'mu', 'lsinv', 'b4', 'asym', 'cubic']:
        if key in os.path.basename(n):
            return key.replace('kr_3', 'kr3')
    return 'other:' + rel.split('/')[2][:28] if rel.startswith('notes/research/') else 'other'


rows = []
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
    h = hashlib.sha1(repr(S).encode()).hexdigest()[:12]
    rel = os.path.relpath(f, REPO)
    rows.append((p, C, len(S), h, family(rel), rel))
rows.sort()
with open(os.path.join(HERE, '..', 'out', 'inventory_all.txt'), 'w') as out:
    for r in rows:
        out.write('%d %d %d %s %s %s\n' % r)
print(len(rows), 'valid sets at', len(set(r[0] for r in rows)), 'primes;',
      len(set((r[0], r[3]) for r in rows)), 'distinct point sets')
