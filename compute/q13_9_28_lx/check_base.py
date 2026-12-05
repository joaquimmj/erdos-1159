#!/usr/bin/env python3
"""Acceptance check of a finished _lx run: every item of items.py all has exactly one ITEM ... UNSAT-VERIFIED
leaves=220/220 line in the given result file, and its base= hash equals sha256/16 of the base CNF rebuilt here with the
flags of item.sh. usage (repo root): python3 compute/<exp>/check_base.py <items_done.txt> [first last]"""
import hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
done = {}
for line in open(sys.argv[1]):
    w = line.split()
    if w and w[0] == 'ITEM':
        assert w[2] == 'UNSAT-VERIFIED' and w[3] == 'leaves=220/220', line
        assert w[1] not in done or done[w[1]] == w[4], 'conflicting lines ' + w[1]
        done[w[1]] = w[4][5:]
items = subprocess.check_output([sys.executable, f'{D}/items.py', 'all'], env=dict(os.environ, PYTHONPATH='src')).decode().split()
lo, hi = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(items))
missing = [i for i in items if i not in done]; extra = [i for i in done if i not in set(items)]
print(f'items {len(items)}, verified lines {len(done)}, missing {len(missing)}, extra {len(extra)}', flush=True)
bad = 0
for it in items[lo:hi]:
    k, s, t, M, Z = it.split('-')
    cnf = subprocess.check_output([sys.executable, f'{D}/gen2.py', '13', k, s, '--drop', 'pt,t4', '--l1', t, '--p0',
                                   M.replace('.', ','), '--size2', '--l2', Z.replace('.', ','), '--elz'],
                                  env=dict(os.environ, PYTHONPATH='src'))
    h = hashlib.sha256(cnf).hexdigest()[:16]
    if h != done.get(it):
        bad += 1; print('MISMATCH', it, h, done.get(it), flush=True)
print(f'checked {hi - lo} base CNFs [{lo},{hi}): {bad} mismatches;', 'ACCEPT' if not (bad or missing or extra) else 'REJECT')
