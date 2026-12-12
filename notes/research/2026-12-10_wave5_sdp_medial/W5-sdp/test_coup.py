import json, sys, numpy as np
from collections import Counter
from sdp3 import Model
from coupling import coupling, all_types
from orbits import true_moments
p = int(sys.argv[1]); fn = sys.argv[2]
m = Model(p, verbose=False)
types = all_types(m, 5)
print('types', len(types))
for line in open(fn):
    if not line.startswith('['): continue
    S = set(json.loads(line)); s = len(S)
    keys, eqs, _ = coupling(m, s, 4, types)
    y = true_moments(m, S)
    # profiles
    f = Counter()
    for x in range(m.N):
        sig = int(x in S)
        loads = [len(S & m.pl.lines[l]) for l in m.pl.ptlines[x]]
        c = Counter(loads); pi = (0, c[1], c[2], c[3], c[4])
        f[('f', sig, pi)] += 1 / m.N
    val = lambda e: sum(cf * (y[k] if k in y else f.get(k, 0)) for k, cf in e.items())
    print('s', s, 'neq', len(eqs), 'max residual', max(abs(val(e)) for e in eqs))
