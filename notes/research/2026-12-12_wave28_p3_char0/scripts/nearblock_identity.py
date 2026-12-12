# Check the general identity for any point set S (|S| = s) in a plane of order q with all loads <= 4:
#   2(t2+t3) - 4 t0 = 5s - 4q - 4 - (s-2q)^2
# on random greedy cap-4 sets (not blocking) in PG(2,q), q = 7, 11, 13, 16.
import random
from common import PG, profile
rng = random.Random(7)
for q in (7, 11, 13, 16):
    g = PG(q); N = len(g.P)
    ptl = [[] for _ in range(N)]
    for j, L in enumerate(g.L):
        for i in L: ptl[i].append(j)
    for trial in range(20):
        load = [0] * N; S = []
        order = list(range(N)); rng.shuffle(order)
        for x in order:
            if all(load[j] < 4 for j in ptl[x]) and rng.random() < 0.7:
                S.append(x)
                for j in ptl[x]: load[j] += 1
        pr = profile(g, S); s = len(S); t = [pr.get(i, 0) for i in range(5)]
        assert max(pr) <= 4
        assert 2 * (t[2] + t[3]) - 4 * t[0] == 5 * s - 4 * q - 4 - (s - 2 * q) ** 2
    print('q', q, 'identity ok on 20 random cap-4 sets; last: s', s, 't0..t4', t)
