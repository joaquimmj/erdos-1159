"""Known (1..4)-sets in PG(2,3^r) built from the Frobenius x -> x^3, used as the 'non-prime' test cases."""
import numpy as np
from gf import GF, Plane


def baer(Pl):
    F = Pl.F
    sub = [a for a in range(F.q) if F.pw(a, 3) == a]
    return sorted({Pl.idx[Pl.normalise(v)] for v in __import__('itertools').product(sub, repeat=3) if any(v)})


def hermitian(Pl):
    F = Pl.F
    e = int(round(F.q ** 0.5)) + 1
    S = []
    for i, (a, b, c) in enumerate(Pl.pts):
        if F.add[F.add[F.pw(a, e), F.pw(b, e)], F.pw(c, e)] == 0:
            S.append(i)
    return S


def two_graph(Pl, sign_pairs=((1,), (-1,))):
    """{(x, x^3)} u {(x, -x^3)} (affine), plus ideal points needed to block missed lines."""
    F = Pl.F
    S = set()
    for x in range(F.q):
        y = F.pw(x, 3)
        S.add(Pl.idx[(x, y, 1)])
        S.add(Pl.idx[(x, int(F.neg[y]), 1)])
    return sorted(S)


if __name__ == '__main__':
    for (p, r) in [(3, 2), (3, 3)]:
        F = GF(p, r); Pl = Plane(F)
        for name, S in [('baer', baer(Pl)), ('hermitian', hermitian(Pl)), ('twograph', two_graph(Pl))]:
            ld = Pl.loads(S)
            print(F.q, name, len(S), 'min', ld.min(), 'max', ld.max(), 'zero-lines', int((ld == 0).sum()))
            if (ld == 0).any():
                Z = np.where(ld == 0)[0]
                # common point of all missed lines?
                common = np.where(Pl.inc[:, Z].all(axis=1))[0]
                print('   missed lines concurrent at', [Pl.pts[c] for c in common])
                if len(common):
                    S2 = sorted(set(S) | {int(common[0])}); ld2 = Pl.loads(S2)
                    print('   +point:', len(S2), ld2.min(), ld2.max())
