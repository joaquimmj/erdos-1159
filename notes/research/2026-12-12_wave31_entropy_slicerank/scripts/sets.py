"""Load and verify the (1..C)-sets used in this memo (point indices in plane.py ordering)."""
import os, re
from plane import Plane
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
_planes = {}
def plane(q):
    if q not in _planes:
        _planes[q] = Plane(q)
    return _planes[q]
def load(name):
    m = re.search(r'q(\d+)', name)
    q = int(m.group(1))
    S = sorted({int(x) for x in open(os.path.join(DATA, name + '.txt')).read().split()})
    P = plane(q)
    ld = P.loads(S)
    return q, S, min(ld), max(ld)
NAMES = ['cap_q11_C4', 'cap_q11_C5', 'cap_q13_C5', 'cap_q17_C5', 'cap_q19_C5', 'cap_q23_C6',
         'cap_q29_C6', 'cap_q31_C6', 'cap_q37_C6',
         'baer_q9', 'q9_unital', 'cap_q9_C4', 'baer_q25', 'cap_q27_C4', 'cap_q27_C6']
if __name__ == '__main__':
    for n in NAMES:
        q, S, lo, hi = load(n)
        print(f'{n:12s} q={q:3d} s={len(S):4d} loads in [{lo},{hi}]')
