"""Per-witness histogram of tangent degrees k_t (k: number of points), for the witness and for a
random minimal subset.  Usage: python3 tangent_hist.py > ../out/tangent_hist.txt"""
import random
from collections import Counter

from pgs import *
from census import prune_min

rng = random.Random(1)
for line in open(os.path.join(HERE, '..', 'out', 'inventory.txt')):
    p, C, s, f = line.split()
    p, C = int(p), int(C)
    if C > 9:
        continue
    pl = Plane(p)
    S = read_set(os.path.join(REPO, f), p)
    k, L = pl.tangent_degrees(S)
    o = list(S)
    rng.shuffle(o)
    M, LM = prune_min(pl, S, L, o)
    km, _ = pl.tangent_degrees(M, LM)
    h = sorted(Counter(k.tolist()).items())
    hm = sorted(Counter(km.tolist()).items())
    print('%4d C=%d |S|=%d %s\n     set:     %s\n     minimal: |M|=%d %s' % (
        p, C, len(S), os.path.basename(f), ' '.join('%d:%d' % x for x in h), len(M), ' '.join('%d:%d' % x for x in hm)))
