"""Grid-closure rate of the collinear-triple system of a point set S in PG(2,q).

Open grid: ordered (X,Y,Z,W) distinct in S plus A in XY, B in ZW, C' in XZ, D in YW (all in S, 8 distinct).
By Lemma 1 of the memo (Cayley-Bacharach for the 3x3 grid is the statement that lines AB and C'D meet),
the grid closes iff M = AB ^ C'D lies in S minus the 8 used points.
Estimator: uniform (X,Y,Z,W), uniform completions, importance weight = product of the 4 completion counts.
Null rate: (k_AB - 2)/(q - 1), k_AB = |AB n S| (the third point placed uniformly on the line).
Output: rho (closure rate), rho0 (null), ratio, and G/n^4 (closed ordered grids / n^4).
Usage: grid_rate.py <label> <q> <spec> [samples] [seed]
  spec: path to witness file | twograph | baer | herm | cubic:<a>,<b> (y^2=x^3+ax+b, affine+O) | random:<n>
"""
import sys, random
from ff import Field, cross, norm, read_points, lines_of, all_points


def field(q):
    for r in range(1, 7):
        if 3 ** r == q and r > 1:
            return Field(3, r)
    return Field(q, 1)


def build(F, spec, rng):
    q = F.q
    if spec == 'twograph':
        S = {(0, 1, 0)}
        for x in range(q):
            y = F.pw(x, 3) if F.r > 1 else pow(x, 3, q)
            S.add(norm(F, (x, y, 1)))
            S.add(norm(F, (x, F.neg[y] if F.r > 1 else (-y) % q, 1)))
        return sorted(S)
    if spec.startswith('halfgraph'):
        t = int(spec.split(':')[1]) if ':' in spec else 3
        return sorted({norm(F, (x, F.pw(x, t) if F.r > 1 else pow(x, t, q), 1)) for x in range(q)})
    if spec.startswith('twograph:'):
        t = int(spec.split(':')[1])
        S = {(0, 1, 0)}
        for x in range(q):
            y = F.pw(x, t)
            S.add(norm(F, (x, y, 1))); S.add(norm(F, (x, F.neg[y], 1)))
        return sorted(S)
    if spec == 'baer':
        sub = [a for a in range(q) if F.pw(a, 3) == a]
        return sorted({norm(F, v) for v in __import__('itertools').product(sub, repeat=3) if any(v)})
    if spec == 'herm':
        e = int(round(q ** 0.5)) + 1
        return [P for P in all_points(F) if F.add(F.add(F.pw(P[0], e), F.pw(P[1], e)), F.pw(P[2], e)) == 0]
    if spec.startswith('cubic:'):
        a, b = map(int, spec[6:].split(','))
        S = [(0, 1, 0)]
        for x in range(q):
            for y in range(q):
                if (y * y - x ** 3 - a * x - b) % q == 0:
                    S.append(norm(F, (x, y, 1)))
        return S
    if spec.startswith('union:'):
        path, ab = spec[6:].rsplit(':', 1)
        return sorted(set(read_points(path, F)) | set(build(F, 'cubic:' + ab, rng)))
    if spec.startswith('random:'):
        n = int(spec[7:])
        return rng.sample(all_points(F), n)
    return read_points(spec, F)


def run(label, q, spec, samples=200000, seed=1):
    rng = random.Random(seed)
    F = field(q)
    S = build(F, spec, rng)
    n = len(S)
    Sidx = {P: i for i, P in enumerate(S)}
    L = lines_of(F, S)
    kmax = max(len(v) for v in L.values())
    lid = {}
    for l, v in L.items():
        for i in v:
            for j in v:
                if i != j:
                    lid[(i, j)] = l
    def third(i, j):
        l = lid.get((i, j))
        if l is None:
            return []
        return [k for k in L[l] if k != i and k != j]
    W = Wc = Wn = 0.0
    deg = 0
    for _ in range(samples):
        X, Y, Z, Wp = rng.sample(range(n), 4)
        tA, tB, tC, tD = third(X, Y), third(Z, Wp), third(X, Z), third(Y, Wp)
        if not (tA and tB and tC and tD):
            continue
        A, B, C, D = rng.choice(tA), rng.choice(tB), rng.choice(tC), rng.choice(tD)
        used = {X, Y, Z, Wp, A, B, C, D}
        if len(used) < 8:
            continue
        w = len(tA) * len(tB) * len(tC) * len(tD)
        lAB = norm(F, cross(F, S[A], S[B]))
        lCD = norm(F, cross(F, S[C], S[D]))
        if lAB == lCD:
            deg += 1
            continue
        M = norm(F, cross(F, lAB, lCD))
        m = Sidx.get(M)
        closed = (m is not None and m not in used)
        kAB = len(L[lAB])
        W += w
        Wc += w * closed
        Wn += w * (kAB - 2) / (q - 1)
    rho = Wc / W if W else float('nan')
    rho0 = Wn / W if W else float('nan')
    # closed ordered grids / n^4  ~= rho * E[w] * (n)_4 / n^4
    G = rho * (W / samples) * n * (n - 1) * (n - 2) * (n - 3) / n ** 4
    line = (f"{label}\tq={q}\tn={n}\tkmax={kmax}\trho={rho:.4f}\trho0={rho0:.4f}\tratio={rho / rho0 if rho0 else float('nan'):.2f}"
            f"\tDelta={(rho - rho0) * W / samples * n * (n - 1) * (n - 2) * (n - 3) / n ** 4:.4f}"
            f"\tG/n^4={G:.4f}\tdegenerate={deg}\tsamples={samples}")
    print(line, flush=True)
    return line


if __name__ == '__main__':
    a = sys.argv
    run(a[1], int(a[2]), a[3], int(a[4]) if len(a) > 4 else 200000, int(a[5]) if len(a) > 5 else 1)
