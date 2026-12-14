"""Upper limit on the exponent saving delta(C) in 'E(A) <= |A|^{3-delta}' for A in F_p^2 with
<= C points per line: generic projections of the box {0..C-1}^d.  Checks: distinct points, max
points on a line, exact energy = ((2C^3+C)/3)^d."""
import random, math, sys
from collections import Counter

def run(C, d, p, seed):
    rnd = random.Random(seed)
    v = [(rnd.randrange(p), rnd.randrange(p)) for _ in range(d)]
    pts = [(0, 0)]
    for (a, b) in v:
        pts = [((x + n * a) % p, (y + n * b) % p) for (x, y) in pts for n in range(C)]
    S = set(pts)
    assert len(S) == len(pts), 'collision'
    pts = list(S)
    # max collinear: for each point, count directions to others
    mx = 0
    for i, (x, y) in enumerate(pts):
        cnt = Counter()
        for (u, w) in pts:
            if (u, w) == (x, y):
                continue
            dx, dy = (u - x) % p, (w - y) % p
            key = ('v',) if dx == 0 else (dy * pow(dx, p - 2, p) % p)
            cnt[key] += 1
        mx = max(mx, 1 + max(cnt.values()))
    r = Counter(((x - u) % p, (y - w) % p) for (x, y) in pts for (u, w) in pts)
    E = sum(c * c for c in r.values())
    N = len(pts)
    return N, mx, E, ((2 * C ** 3 + C) // 3) ** d, math.log(E) / math.log(N)

if __name__ == '__main__':
    p = 1000000007
    out = open('../out/deepen_cube.txt', 'w')
    out.write('C d p N max_points_on_a_line E E_formula log_N(E) predicted_exponent\n')
    for C, d in [(2, 6), (2, 8), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3)]:
        N, mx, E, Ef, ex = run(C, d, p, seed=C * 100 + d)
        pe = math.log((2 * C ** 3 + C) / 3) / math.log(C)
        line = f'{C} {d} {p} {N} {mx} {E} {Ef} {ex:.4f} {pe:.4f}'
        print(line, flush=True); out.write(line + '\n')
