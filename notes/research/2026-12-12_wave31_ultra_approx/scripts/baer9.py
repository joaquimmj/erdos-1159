"""Write the Baer subplane PG(2,3) of PG(2,9) (loads 1 or 4) in ls encoding to ../data/baer_q9.txt."""
import gf
P = gf.Plane(9); mu = P.F['mu']
sub = [x for x in range(9) if mu[mu[x, x], x] == x]       # x^3 = x
S = [j for j, v in enumerate(P.pts) if all(int(c) in sub for c in v)]
L = P.loads(S); print(len(S), sorted(set(L.tolist())))
with open('../data/baer_q9.txt', 'w') as f:
    for j in S: f.write('%d %d %d\n' % tuple(P.pts[j]))
