"""Sanity checks for Lemma 1 (Cayley-Bacharach for a 3x3 grid is the incidence L3 ^ K3) and Lemma 2
(pencil identity sum_lambda |E_lambda n U| = |U| + p |U n B|) over F_p.
Random open grids: X,Y,Z,W random, A on XY, B on ZW, C' on XZ, D on YW random F_p-points (no set U needed).
Checks: (a) the 8 points impose 8 independent conditions on cubics (pencil = 2-dim space);
(b) every cubic of the pencil vanishes at M = AB ^ C'D; (c) base locus over F_p is exactly the 9 points;
(d) the pencil identity for a random U containing or not containing M."""
import random, sys
p = int(sys.argv[1]) if len(sys.argv) > 1 else 31
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 40
rng = random.Random(5)
MON = [(i, j, 3 - i - j) for i in range(4) for j in range(4 - i)]  # 10 cubic monomials


def cross(u, v):
    return ((u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p)


def norm(u):
    for x in u:
        if x % p:
            t = pow(x, p - 2, p)
            return tuple(y * t % p for y in u)


def ev(c, P):
    return sum(ci * pow(P[0], a, p) * pow(P[1], b, p) * pow(P[2], e, p) for ci, (a, b, e) in zip(c, MON)) % p


def nullspace(rows, n):
    rows = [r[:] for r in rows]; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r], rows[k] = rows[k], rows[r]
        inv = pow(rows[r][c], p - 2, p); rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-rows[i][f]) % p
        basis.append(v)
    return basis


def rpt():
    return norm((rng.randrange(p), rng.randrange(p), 1))


def on_line(P, Q):
    t = rng.randrange(1, p)
    return norm(tuple((a + t * b) % p for a, b in zip(P, Q)))

PTS = [(1, a, b) for a in range(p) for b in range(p)] + [(0, 1, b) for b in range(p)] + [(0, 0, 1)]
ok = 0; done = 0
while done < trials:
    X, Y, Z, W = rpt(), rpt(), rpt(), rpt()
    A, B, C, D = on_line(X, Y), on_line(Z, W), on_line(X, Z), on_line(Y, W)
    eight = [X, Y, A, Z, W, B, C, D]
    if len(set(eight)) < 8: continue
    lAB, lCD = norm(cross(A, B)), norm(cross(C, D))
    if lAB == lCD: continue
    M = norm(cross(lAB, lCD))
    if M in eight: continue
    # skip degenerate: some row/column lines coincide
    lines = {norm(cross(X, Y)), norm(cross(Z, W)), lCD, norm(cross(X, Z)), norm(cross(Y, W)), lAB}
    if len(lines) < 6: continue
    done += 1
    rows = [[pow(P[0], a, p) * pow(P[1], b, p) * pow(P[2], e, p) % p for (a, b, e) in MON] for P in eight]
    ns = nullspace(rows, 10)
    a_ = len(ns) == 2
    b_ = all(ev(c, M) == 0 for c in ns)
    base = [P for P in PTS if all(ev(c, P) == 0 for c in ns)]
    c_ = sorted(base) == sorted(eight + [M])
    # pencil identity: members lambda*F0 + mu*F1 for (lambda:mu) in P^1(F_p)
    U = set(rng.sample(PTS, 3 * p)) | set(eight[:5])
    d_ = True
    for withM in (False, True):
        UU = (U | {M}) if withM else (U - {M})
        tot = 0
        for lm in [(1, t) for t in range(p)] + [(0, 1)]:
            cc = [(lm[0] * x + lm[1] * y) % p for x, y in zip(*ns)]
            tot += sum(1 for P in UU if ev(cc, P) == 0)
        d_ &= tot == len(UU) + p * len(UU & set(base))
    ok += a_ and b_ and c_ and d_
print(f"p={p}: {ok}/{trials} random 3x3 grids pass (a) pencil dim 2, (b) M on every member, (c) F_p-base locus = 9 points, (d) pencil identity")
