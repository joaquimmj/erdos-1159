#!/usr/bin/env python3
"""Rebuild every CNF of the pruned all-t4 split of case (k, s) and compare sha256/16 with the accepted ITEM lines.
usage: python3 compute/allt4p/rehash.py k s ITEMS_FILE [JOBS]   (exit 0 iff all equal)"""
import hashlib, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(D, '..', 'typeprune', 'gen826allR.py')
k, s = sys.argv[1], sys.argv[2]
exp = [l.split('\t') for l in subprocess.run([sys.executable, os.path.join(D, 'mkcasep.py'), k, s], capture_output=True, text=True, check=True).stdout.split('\n') if l]
got = {}
for ln in open(sys.argv[3]):
    c = ln.rstrip('\n').split('\t')
    if len(c) == 16 and c[0] == 'ITEM' and c[10] == 's UNSATISFIABLE' and c[11] == 's VERIFIED': got[int(c[1])] = c[14]
def h(e):
    i, ty, M, T, B2, B3, t, Z, R = e
    out = subprocess.run([sys.executable, G, '13', k, s, '--p0type', ty, '--l1', t, '--l2', Z,
                          '--p0', M, '--pencil', f'{M};{T};{B2};{B3}', '--t4set', R], check=True, capture_output=True).stdout
    return int(i), hashlib.sha256(out).hexdigest()[:16]
bad = 0
with ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else os.cpu_count()) as ex:
    for i, hh in ex.map(h, exp):
        if got.get(i) != hh: bad += 1
print(f'case {k}-{s}: {len(exp)} CNFs rebuilt, mismatches {bad}'); print('REHASH OK' if not bad else 'REHASH FAILED'); sys.exit(1 if bad else 0)
