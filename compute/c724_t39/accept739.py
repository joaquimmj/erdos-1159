#!/usr/bin/env python3
"""Acceptance check for 7-24, t4 = 39 (NOTE.md): every item idx in 0..18479 appears exactly once in the
ITEM lines given, with the (rep, l1, Z) that run.sh derives from idx, 's UNSATISFIABLE' and 's VERIFIED'.
usage: python3 compute/c724_t39/accept739.py results/q13_724_t39/items_done.txt"""
import sys, itertools
N, L1 = 14 * 6 * 220, (2, 3, 4, 5, 6, 12)
Zs = list(itertools.combinations(range(1, 13), 3))
seen, bad = {}, []
for f in sys.argv[1:]:
    for ln in open(f):
        c = ln.rstrip('\n').split('\t')
        if not c or c[0] != 'ITEM': continue
        i = int(c[1]); g, z = divmod(i, 220); r, j = divmod(g, 6)
        exp = [str(r + 1), str(L1[j]), ','.join(map(str, Zs[z]))]
        if len(c) != 11 or c[2:5] != exp or c[5] != 's UNSATISFIABLE' or c[6] != 's VERIFIED': bad.append(ln.strip())
        if i in seen: bad.append('duplicate ' + str(i))
        seen[i] = c
miss = [i for i in range(N) if i not in seen]
print(f'items {len(seen)}/{N}, missing {len(miss)}, bad {len(bad)}')
for b in bad[:10]: print('BAD', b)
if miss: print('first missing', miss[:10])
print('ACCEPTED: all 18,480 items UNSAT, DRAT-verified' if not miss and not bad and len(seen) == N else 'NOT ACCEPTED')
sys.exit(0 if not miss and not bad else 1)
