"""Birthday test: in a G36-invariant (1..K)-set, generic 36-orbits sit on member pairs {t, Ft}. Is the number of
member pairs carrying >= 2 orbits of S larger than for the same number of generic orbits drawn uniformly?
usage: pairstats.py file p [file p ...]"""
import sys, numpy as np
from collections import Counter
from pg import *
from hybrid import gens, orbit_labels

rng = np.random.default_rng(7)
args = sys.argv[1:]
cache = {}
for f, p in zip(args[::2], args[1::2]):
    p = int(p)
    if p not in cache:
        P = all_points(p); lab = orbit_labels(P, p, gens(p, 'G36'))
        t = hesse_param(P, p)
        sz = np.bincount(lab)
        # member set of each orbit (smooth members only, generic size-36 orbits)
        sing = {(3 * pow(root3(p), k, p)) % p for k in range(3)}
        ms = {}
        for o in range(len(sz)):
            if sz[o] != 36: continue
            ts = frozenset(t[lab == o].tolist())
            if -1 in ts or ts & sing: continue
            ms[o] = ts
        cache[p] = (P, lab, ms)
    P, lab, ms = cache[p]
    S = read_set(f); idx = index_of(S, p)
    ol = set(lab[idx].tolist())
    if not all(((lab == o).sum() == np.isin(idx, np.nonzero(lab == o)[0]).sum()) for o in ol):
        print(f, 'not G36-invariant (core+remainder); using core orbits only')
    cnt = Counter(Counter(idx_lab for idx_lab in lab[idx].tolist()))
    full = [o for o in ol if (lab[idx] == o).sum() == (lab == o).sum()]
    gen = [o for o in full if o in ms]
    obs = sum(1 for c in Counter(ms[o] for o in gen).values() if c >= 2)
    keys = list(ms)
    sims = []
    for _ in range(20000):
        pick = rng.choice(len(keys), len(gen), replace=False)
        sims.append(sum(1 for c in Counter(ms[keys[i]] for i in pick).values() if c >= 2))
    sims = np.array(sims)
    npairs = len(set(ms.values()))
    print('%s p=%d generic36=%d of %d (member-sets %d): pairs with >=2 orbits obs=%d, random mean=%.2f, P(>=obs)=%.3f' % (
        f.split('/')[-1], p, len(gen), len(keys), npairs, obs, sims.mean(), (sims >= obs).mean()))
