import sys, json
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
lab_base = ['#S', '#O'] + ['%s:a%d' % (c, i) for i in range(1, 5) for c in 'SO'] + ['sum t', 'sum i t', 'sum i(i-1) t']
lab_pair = ['#S', '#O'] + ['%s:a%d' % (c, i) for i in range(1, 5) for c in 'SO'] + ['C(a%d,2)' % (i+1) if i == j else 'a%d a%d' % (i+1, j+1) for i in range(4) for j in range(i, 4)]
f, qq, ss = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for line in open(f):
    d = json.loads(line)
    if d['q'] != qq or d['s'] != ss: continue
    y = [F(v) for v in d['farkas']]; lab = lab_pair if 't' in d else lab_base
    if 't' in d:
        t = tuple(F(v) for v in d['t']); rows, b, cols = build(qq, ss, tfix=t, pairs=True)
    else: rows, b, cols = build(qq, ss)
    assert check_farkas_exact(rows, b, y)
    print(d.get('t'), ' '.join('%s=%s' % (l, v) for l, v in zip(lab, y) if v), '| y.b =', sum(a*c for a, c in zip(y, b)))
