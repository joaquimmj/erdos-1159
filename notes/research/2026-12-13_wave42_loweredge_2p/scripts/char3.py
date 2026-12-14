"""Calibration at q = 9, 27: the two-additive-graph set S_A = G(x^3) u G(nu x^3) u {(0:1:0)} (W33 Theorem A, Q = 3).
Reports size, load spectrum, minimal blocking subsets found by greedy deletion (random orders), the load residues
mod 3 of those minimal subsets, and the number of lines not 1 mod 3 (the Szonyi-Weiner defect)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import field, lines_of, loads, profile
for q in (9, 27):
    F = field(q); M = F.mul; Ls = lines_of(q, F)
    cube = [M[M[x][x]][x] for x in range(q)]
    G = set(cube[x] for x in range(1, q))          # (q-1)/2 ... squares? x^(Q-1)=x^2 -> G = squares
    sq = set(M[x][x] for x in range(1, q))
    nu = next(a for a in range(1, q) if a not in sq)
    S = set(x*q + cube[x] for x in range(q)) | set(x*q + M[nu][cube[x]] for x in range(q)) | {q*q + q}
    ld = loads(S, Ls)
    print('q=%d |S|=%d (2q%+d) loads %s ; lines not 1 mod 3: %d of %d' % (q, len(S), len(S)-2*q, profile(S, Ls),
          sum(1 for x in ld if x % 3 != 1), len(Ls)))
    # point-line incidence for greedy minimalisation
    inc = {P: [] for P in range(q*q+q+1)}
    for i, l in enumerate(Ls):
        for P in l: inc[P].append(i)
    sizes = []
    rng = random.Random(1)
    for trial in range(200):
        B = set(S); cur = loads(B, Ls)
        order = list(S); rng.shuffle(order)
        for P in order:
            if all(cur[i] >= 2 for i in inc[P]):
                B.remove(P)
                for i in inc[P]: cur[i] -= 1
        sizes.append(len(B))
        if trial == 0:
            print('   a minimal blocking subset: size %d, loads %s, lines not 1 mod 3: %d' % (len(B), profile(B, Ls), sum(1 for x in cur if x % 3 != 1)))
    print('   minimal subsets over 200 greedy orders: sizes %d..%d ; 3(q+1)/2 = %.1f' % (min(sizes), max(sizes), 1.5*(q+1)))
