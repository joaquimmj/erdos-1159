#!/usr/bin/env python3
"""Check a Theorem T4 run: every line of canon4.txt has exactly one ITEM line, verdict UNSATISFIABLE with drat-trim
s VERIFIED, and (for every NTH item, default all) the CNF rebuilt from the candidate has the recorded sha256 prefix.
usage: check4.py canon4.txt out_files... [--nth N]"""
import sys, os, hashlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from cnf4 import build, spec_units
args = [a for a in sys.argv[1:] if not a.startswith('--')]; nth = int(sys.argv[sys.argv.index('--nth') + 1]) if '--nth' in sys.argv else 1
args = [a for a in args if a != str(nth)] if '--nth' in sys.argv else args
C = [l.split()[1:] for l in open(args[0])]; p = 13
seen = {}
for fn in args[1:]:
    for l in open(fn):
        if not l.startswith('ITEM'): continue
        f = l.split(); i = int(f[1]); assert i not in seen, ('duplicate', i); seen[i] = f
assert sorted(seen) == list(range(len(C))), ('missing', len(C) - len(seen))
bad = [i for i, f in seen.items() if f[2:4] != C[i] or f[4] != 'UNSATISFIABLE' or f[7] != 'VERIFIED']
assert not bad, ('not closed', bad[:10])
base = {}; nh = 0
for i in range(0, len(C), nth):
    Tt, Rt = C[i]; T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
    if T not in base:
        cnf, _, _ = build(p, 24, {m: None for m in T}, [m for m in range(p) if m not in T], 1, lean=True)
        base[T] = (cnf, ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl))
    cnf, txt = base[T]
    u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
    body = f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u)
    assert hashlib.sha256(body.encode()).hexdigest()[:16] == seen[i][5], ('hash', i); nh += 1
st = sorted(float(f[8]) for f in seen.values()); ck = sorted(float(f[9]) for f in seen.values())
print(f'OK: {len(C)}/{len(C)} candidates UNSATISFIABLE with drat-trim s VERIFIED; {nh} CNF hashes rebuilt and matched; '
      f'solve max {st[-1]:.2f}s total {sum(st):.0f}s, check max {ck[-1]:.2f}s total {sum(ck):.0f}s')
