#!/usr/bin/env python3
"""knuth.cnf_text with one extra line split equals gen2.py --lx (same clause multiset); without units equals gen2.py."""
import subprocess, sys, os
from knuth import cnf_text
D = os.path.dirname(os.path.abspath(__file__))
def cls(text): return sorted(l for l in text.splitlines() if l and l[0] not in 'cp')
for k, s, t, M, Z, lx in [(8, 25, 3, (2, 3, 4, 5, 6, 7), (1, 2, 3), (2, {4, 9, 11})),
                          (9, 28, 2, (2, 3, 4, 5, 7, 9, 10), (8, 9, 11), (2, {1, 4, 12}))]:
    base = ['python3', f'{D}/gen2.py', '13', str(k), str(s), '--drop', 'pt,t4', '--l1', str(t), '--p0', ','.join(map(str, M)),
            '--size2', '--l2', ','.join(map(str, Z)), '--elz']
    g0 = subprocess.run(base, capture_output=True, text=True).stdout
    g1 = subprocess.run(base + ['--lx', f"{lx[0]}:{','.join(map(str, sorted(lx[1])))}"], capture_output=True, text=True).stdout
    assert cls(cnf_text(k, s, t, M, Z, [])) == cls(g0)
    assert cls(cnf_text(k, s, t, M, Z, [lx])) == cls(g1)
    print('ok', k, s, t, M, Z, lx)
