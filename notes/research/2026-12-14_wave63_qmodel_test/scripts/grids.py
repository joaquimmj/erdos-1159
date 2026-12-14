"""Ordered 3x3 grids (grid_dispersion.md section 1 definition: nine distinct entries,
rows and columns ordered collinear triples of the system) on the char-3 sets.
Exact counts at q = 27; Monte-Carlo closure rates at q = 81, 243.
Closure rate = P(a valid M exists | leading square X,Y,Z,W and A,B,C',D chosen)."""
import sys, json, random
from itertools import permutations
import numpy as np
from qsets import build

def system(PL, S, members, exact=None):
    """op[i][j] = set of k such that (i,j,k) is an ordered collinear triple of distinct
    members on a line of the plane; exact=k keeps only lines with exactly k members."""
    mem = list(members); pos = {v: i for i, v in enumerate(mem)}
    n = len(mem)
    lines = {}
    for a in range(n):
        for b in range(a + 1, n):
            L = PL.line_through(PL.pts[mem[a]], PL.pts[mem[b]])
            lines.setdefault(L, set()).update((a, b))
    op = [[set() for _ in range(n)] for _ in range(n)]
    for L, pts in lines.items():
        if len(pts) < 3 or (exact and len(pts) != exact):
            continue
        for i, j, k in permutations(pts, 3):
            op[i][j].add(k)
    return op

def count_grids(op):
    n = len(op)
    cnt = 0
    nz = [[j for j in range(n) if op[i][j]] for i in range(n)]
    for x in range(n):
        for y in nz[x]:
            for z in nz[x]:
                if z == y:
                    continue
                for w in nz[z]:
                    if w in (x, y) or not op[y][w]:
                        continue
                    for a in op[x][y]:
                        for c in op[x][z]:
                            for b in op[z][w]:
                                for d in op[y][w]:
                                    used = {x, y, z, w, a, b, c, d}
                                    if len(used) == 8:
                                        cnt += len((op[a][b] & op[c][d]) - used)
    return cnt

def closure_rate(op, trials, rng):
    n = len(op)
    nz = [[j for j in range(n) if op[i][j]] for i in range(n)]
    ok = tot = 0
    while tot < trials:
        x = rng.randrange(n)
        if not nz[x]:
            continue
        y = rng.choice(nz[x]); z = rng.choice(nz[x]); 
        if z == y or not nz[z]:
            continue
        w = rng.choice(nz[z])
        if w in (x, y) or not op[y][w]:
            continue
        a = rng.choice(sorted(op[x][y])); c = rng.choice(sorted(op[x][z]))
        b = rng.choice(sorted(op[z][w])); d = rng.choice(sorted(op[y][w]))
        used = {x, y, z, w, a, b, c, d}
        if len(used) < 8:
            continue
        tot += 1
        ok += bool((op[a][b] & op[c][d]) - used)
    return ok / tot

if __name__ == '__main__':
    res = {}
    rng = random.Random(7)
    F, PL, nu, g1, g2, cusp, S = build(3, 3, 3)
    origin = PL.idx[(0, 0, 1)]
    R = [v for v in S if v not in set(g1) and v != cusp]
    for name, mem, ex in [('graph1_exact3', g1, 3), ('SA27_all', S, None), ('R27_in_S', R, None)]:
        if name == 'R27_in_S':
            # collinear triples of S lying inside R: build from S lines, keep R-members
            opS = system(PL, S, S); idx = [S.index(v) for v in mem]
            pos = {v: i for i, v in enumerate(idx)}
            op = [[set(pos[k] for k in opS[i][j] if k in pos) for j in idx] for i in idx]
        else:
            op = system(PL, S, mem, ex)
        n = len(mem)
        g = count_grids(op)
        res[name] = dict(n=n, grids=g, density=g / n ** 4, closure=closure_rate(op, 20000, rng))
        print(name, res[name]); sys.stdout.flush()
    for (r, t) in [(4, 3), (5, 3), (5, 9)]:
        F, PL, nu, g1, g2, cusp, S = build(3, r, t)
        op1 = system(PL, S, g1, 3)
        opS = system(PL, S, S)
        res[f'q{F.q}_t{t}'] = dict(graph1_closure=closure_rate(op1, 20000, rng),
                                   SA_all_closure=closure_rate(opS, 20000, rng))
        print(F.q, t, res[f'q{F.q}_t{t}']); sys.stdout.flush()
    json.dump(res, open('out/grids.json', 'w'), indent=1)
