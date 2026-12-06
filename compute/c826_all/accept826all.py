#!/usr/bin/env python3
"""Acceptance check for 8-26, all t4 (compute/c826_all/NOTE.md): every item idx in 0..6599 appears exactly once in the
ITEM lines given, with the (rep, l1, Z) that run.sh derives from idx, 's UNSATISFIABLE' and 's VERIFIED'.
usage: python3 compute/c826_all/accept826all.py <files with the ITEM lines of all runs>"""
import sys, itertools
N, L1 = 10 * 3 * 220, (2, 3, 4)
Zs = list(itertools.combinations(range(1, 13), 3))
seen, bad = {}, []
for f in sys.argv[1:]:
    for ln in open(f):
        c = ln.rstrip('\n').split('\t')
        if not c or c[0] != 'ITEM' or (len(c) > 2 and c[2] == 'NOT-STARTED'): continue   # re-run through todo.txt
        if len(c) > 5 and c[5] in ('s NO VERDICT', 's UNKNOWN'): continue   # timed out: re-run; missing unless a re-run is UNSAT
        if len(c) > 6 and c[5] == 's UNSATISFIABLE' and c[6] in ('-', ''): continue   # drat-trim gave no verdict (timeout): re-run
        i = int(c[1])
        if not 0 <= i < N: bad.append('index out of range ' + ln.strip()); continue
        g, z = divmod(i, 220); r, j = divmod(g, 3)
        exp = [str(r + 1), str(L1[j]), ','.join(map(str, Zs[z]))]
        if len(c) != 11 or c[2:5] != exp or c[5] != 's UNSATISFIABLE' or c[6] != 's VERIFIED': bad.append(ln.strip())
        if i in seen: bad.append('duplicate ' + str(i))
        seen[i] = c
miss = [i for i in range(N) if i not in seen]
print(f'items {len(seen)}/{N}, missing {len(miss)}, bad {len(bad)}')
for b in bad[:10]: print('BAD', b)
if miss: print('first missing', miss[:10])
print('ACCEPTED: all 6,600 items UNSAT, DRAT-verified' if not miss and not bad and len(seen) == N else 'NOT ACCEPTED')
sys.exit(0 if not miss and not bad and len(seen) == N else 1)
