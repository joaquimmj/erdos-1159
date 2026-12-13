"""S_A(q) = graph(x^3) u graph(x^3/nu) u {(0,1,0)} and S_A + (1,0,0): loads and C3 type, q = 9, 27, 81."""
import sys, plane, types27
for q in map(int, sys.argv[1:]):
    F = plane.field(q); P = plane.PG2(F)
    nu = next(a for a in range(2, q) if F.log[a] % 2 == 1)
    inu = F.inv[nu]
    S = set()
    for x in range(q):
        c = F.mul[F.mul[x][x]][x]
        S.add(P.P((x, c, 1))); S.add(P.P((x, F.mul[c][inu], 1)))
    S.add(P.P((0, 1, 0)))
    for name, T in (('S_A', S), ('S_A+B', S | {P.P((1, 0, 0))})):
        T = sorted(T); ld = P.loads(T)
        cl = types27.classify(P, T) if q <= 27 else 'skipped'
        print(f'q={q} {name} |S|={len(T)} loads={sorted(set(ld))} centres={cl}', flush=True)
