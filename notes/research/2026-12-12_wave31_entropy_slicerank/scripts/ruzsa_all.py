"""Ruzsa self-distance over ALL charts for the q = 9, 25, 27 sets and two prime witnesses."""
import random, math
from sets import load, plane
from entropy import ruzsa
rng = random.Random(2)
for name in ['cap_q9_C4', 'q9_unital', 'cap_q27_C4', 'cap_q27_C6', 'cap_q13_C5', 'cap_q29_C6']:
    q, S, lo, C = load(name); P = plane(q)
    r = ruzsa(P, S, 10**9, rng)
    r.sort()
    print(f'{name:12s} q={q} s={len(S)} charts={len(r)} best d={r[0][0]:.3f} doubling={r[0][1]:.2f} n_aff={r[0][2]}'
          f'; 5 smallest d: {[round(x[0],3) for x in r[:5]]}; min doubling {min(x[1] for x in r):.2f}', flush=True)
