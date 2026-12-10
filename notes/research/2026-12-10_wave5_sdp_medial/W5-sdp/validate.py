from orbits import *
import sys, json, numpy as np
p = int(sys.argv[1]); fn = sys.argv[2]
m = Model(p, triple_anchor='--tri' in sys.argv)
for line in open(fn):
    line = line.strip()
    if not line.startswith('['): continue
    S = json.loads(line)
    # check cap
    loads = [len(set(S) & l) for l in m.pl.lines]
    print('size', len(S), 'loads', min(loads), max(loads))
    y = true_moments(m, S)
    val = lambda e: sum(c*y[k] for k, c in e.items())
    print(' min lin_ge', min(val(e) for e in m.lin_ge if e), ' max|eq|', max(abs(val(e)) for e in m.lin_eq if e))
    for name, ents, Ls in m.psd:
        Mx = sum(val(e)*Li for e, Li in zip(ents, Ls))
        print(' ', name, 'min eig', np.linalg.eigvalsh((Mx+Mx.T)/2).min())
    print(' s =', m.N*y[m.cn([0])])
