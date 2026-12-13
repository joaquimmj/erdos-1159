"""YES-type sets at q = 9, 27 (own constructions) and reading of repo witnesses."""
from pg2 import GF, norm, all_points, dot


def baer9(F):  # PG(2,3) inside PG(2,9): points with coordinates in the prime subfield {0,1,2}
    return sorted({norm(F, v) for v in all_points(F) if all(x < 3 for x in v)})


def unital9(F):  # Hermitian curve x^4 + y^4 + z^4 = 0 over F_9
    return [v for v in all_points(F) if F.add[F.add[F.pw(v[0], 4), F.pw(v[1], 4)], F.pw(v[2], 4)] == 0]


def gamma(F):  # affine graph {(x, x^3)}: SG-free in characteristic 3
    return [(x, F.pw(x, 3), 1) for x in range(F.q)]


def twograph(F):
    """{(x, x^3)} u {(x, -x^3)} plus one ideal point chosen to minimise max load with min load >= 1."""
    from pg2 import line_loads
    G = [(x, F.pw(x, 3), 1) for x in range(F.q)] + [(x, int(F.neg[F.pw(x, 3)]), 1) for x in range(F.q)]
    G = sorted({norm(F, v) for v in G})
    best = None
    for m in [(1, m, 0) for m in range(F.q)] + [(0, 1, 0)]:
        P = G + [norm(F, m)]
        ll = line_loads(F, P)
        if ll.min() >= 1 and (best is None or ll.max() < best[0]):
            best = (int(ll.max()), P)
    return best[1]
