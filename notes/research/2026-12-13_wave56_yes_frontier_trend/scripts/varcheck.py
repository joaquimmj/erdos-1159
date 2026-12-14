"""second moment of line-class loads for best unions: Singer D (fixed by the pair identity) vs random-control D.
usage: python3 varcheck.py file.jsonl [RANDD seed used for that file or 0]"""
import sys, json, numpy as np
from singerk import getD, rand_frob_D
seed = int(sys.argv[2])
for l in open(sys.argv[1]):
    r = json.loads(l)
    if not r.get('best'): continue
    p, m, d = r['p'], r['m'], r['d']; N = p * p + p + 1
    D = rand_frob_D(p, seed) if seed else getD(p)[0]
    L = np.bincount(D % m, minlength=m)
    T = sorted({t for o in r['best_res'] for t in o}); j = np.arange(m)
    ld = sum(L[(t - j) % m] for t in T)          # load on line class j (each class = d lines)
    S = len(T) * d
    s2 = int((ld.astype(np.int64) ** 2).sum()) * d
    print(p, d, r['f'], 'cap', r['best'], '|S|', S, 'sum load^2 =', s2, ' pair identity |S|(|S|+p) =', S * (S + p),
          ' ratio %.3f' % (s2 / (S * (S + p))))
