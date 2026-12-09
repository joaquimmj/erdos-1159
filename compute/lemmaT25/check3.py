#!/usr/bin/env python3
"""Acceptance check of the T3 run (analogue of compute/n4h/check4.py): every candidate of canon3.txt has exactly one
ITEM line (duplicates from resumed runs must agree), verdict UNSATISFIABLE with drat-trim s VERIFIED, and the CNF
rebuilt by cnfr.buildr (|S \\ l| = 22, 1..3 further points of l in S) has the recorded sha256 prefix.
usage: check3.py canon3.txt out_files..."""
import sys, os, hashlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '../n4h'))
from cnf4 import spec_units
from cnfr import buildr
C = [l.split()[1:] for l in open(sys.argv[1])]; p = 13
seen = {}
for fn in sys.argv[2:]:
    for l in open(fn):
        f = l.split()
        if not f or f[0] != 'ITEM' or len(f) != 10: continue
        i = int(f[1])
        if i in seen: assert seen[i][2:6] == f[2:6], ('conflicting duplicate', i)
        else: seen[i] = f
missing = [i for i in range(len(C)) if i not in seen]
assert not missing, ('missing', len(missing), missing[:10])
bad = [i for i, f in seen.items() if f[2:4] != C[i] or f[4] != 'UNSATISFIABLE' or f[7] != 'VERIFIED']
assert not bad, ('not closed', bad[:10])
base = {}
for i in range(len(C)):
    Tt, Rt = C[i]; T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
    if T not in base:
        cnf, _, _ = buildr(p, 22, {m: None for m in T}, [m for m in range(p) if m not in T], 1, 3, lean=True)
        base[T] = (cnf, ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl))
    cnf, txt = base[T]
    u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
    body = f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u)
    assert hashlib.sha256(body.encode()).hexdigest()[:16] == seen[i][5], ('hash', i)
st = sorted(float(f[8]) for f in seen.values()); ck = sorted(float(f[9]) for f in seen.values())
print(f'OK: {len(C)}/{len(C)} T3 candidates UNSATISFIABLE with drat-trim s VERIFIED; {len(C)} CNF hashes rebuilt and matched; '
      f'solve max {st[-1]:.1f}s total {sum(st):.0f}s, check max {ck[-1]:.1f}s total {sum(ck):.0f}s')
