"""Deduplicate (up to scalar) and classify words written by deepen_bz.c / deepen_bz2.c.
Types: c*line, c*(l1-l2), c*(l1+l2), other.  Usage: python3 deepen_classify.py FILE"""
import sys, collections, numpy as np
import deepen_pg9 as g
known = {}
for a in range(91):
    known[tuple(g.INC[a] % 3)] = 'line'
    for b in range(91):
        if a != b:
            known[tuple((g.INC[a] - g.INC[b]) % 3)] = 'l1-l2'
            known[tuple((g.INC[a] + g.INC[b]) % 3)] = 'l1+l2'
def canon(w):
    w = np.array(w); i = np.nonzero(w)[0][0]
    return tuple((w * (1 if w[i] == 1 else 2)) % 3)
words = {canon([int(c) for c in l.strip()]) for l in open(sys.argv[1]) if l.strip()}
cnt = collections.Counter((int(np.count_nonzero(w)), known.get(w, 'OTHER')) for w in words)
print('distinct words up to scalar:', len(words)); print(sorted(cnt.items()))
