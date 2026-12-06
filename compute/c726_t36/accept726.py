#!/usr/bin/env python3
"""Acceptance check for 7-26, t4 = 36 (NOTE.md, frame D): every leaf idx in 0..332709 appears exactly once in the ITEM lines
given, with the (lam, Zinf, Z0, Z1) of line idx of leaves726.txt.gz (sha256 prefix 7445351fdd85004a), 's UNSATISFIABLE' and
's VERIFIED'.
usage: python3 compute/c726_t36/accept726.py items_done.txt [more files]"""
import sys, os, gzip, hashlib
D = os.path.dirname(os.path.abspath(__file__))
raw = gzip.open(os.path.join(D, 'leaves726.txt.gz'), 'rb').read()
assert hashlib.sha256(raw).hexdigest()[:16] == '7445351fdd85004a'
L = [l.split() for l in raw.decode().splitlines()]; N = len(L); assert N == 332710
seen, bad = {}, []
for f in sys.argv[1:]:
    for ln in open(f):
        c = ln.rstrip('\n').split('\t')
        if not c or c[0] != 'ITEM': continue
        i = int(c[1])
        if len(c) != 12 or not 0 <= i < N or c[2:6] != L[i] or c[6] != 's UNSATISFIABLE' or c[7] != 's VERIFIED': bad.append(ln.strip()); continue
        if i in seen: bad.append('duplicate ' + str(i))
        seen[i] = c
miss = [i for i in range(N) if i not in seen]
print(f'items {len(seen)}/{N}, missing {len(miss)}, bad {len(bad)}')
for b in bad[:10]: print('BAD', b)
if miss: print('first missing', miss[:10])
ok = not miss and not bad and len(seen) == N
print('ACCEPTED: all 332,710 leaves UNSAT, DRAT-verified' if ok else 'NOT ACCEPTED')
sys.exit(0 if ok else 1)
