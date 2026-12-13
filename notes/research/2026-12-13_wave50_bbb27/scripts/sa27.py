"""S_A(q) = graph(x^3) u graph(nu x^3) u {(0,1,0)} (nu a non-square) in the gf.py plane; writes point ids.
Usage: python3 sa27.py h out.txt"""
import sys, gf
h = int(sys.argv[1]); P = gf.Plane(h); F = P.F; q = F.q
sq = {F.mul[a][a] for a in range(1, q)}
nu = next(a for a in range(1, q) if a not in sq)
cube = lambda x: F.mul[F.mul[x][x]][x]
S = {P.P((x, cube(x), 1)) for x in range(q)} | {P.P((x, F.mul[nu][cube(x)], 1)) for x in range(q)} | {P.P((0, 1, 0))}
ld = P.loads(S)
print(len(S), sorted(set(ld)))
open(sys.argv[2], 'w').write(' '.join(map(str, sorted(S))) + '\n')
