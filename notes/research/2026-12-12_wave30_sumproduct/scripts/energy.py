"""Additive energy of the affine part S minus l, for every line l (affine structure with l at infinity).

E(A) = #{(a,b,c,d) in A^4 : a+b = c+d},  A = S \\ l  viewed in AG(2,q) = PG(2,q) \\ l.
Normalised: e(l) = E(A)/|A|^3 in (0,1].  Random level ~ (2|A|^2 + |A|^4/q^2)/|A|^3.
Prime q: 2-D FFT on Z_p^2.  q = 3^r: direct pair counting with the GF addition table.
Usage: python3 energy.py  (runs the test bed, writes ../out/energy.txt)"""
import sys, os, random
import numpy as np
from gf import GF, Plane, read_witness
from constructions import baer, hermitian, two_graph

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))


def frame_for_line(F, L):
    """3x3 matrix T over F with third row L, invertible."""
    q = F.q
    for r1 in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        for r2 in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
            T = [r1, r2, tuple(L)]
            if det(F, T) != 0:
                return T
    raise RuntimeError


def det(F, T):
    m, a = F.mul, F.add
    s = lambda x, y: F.sub(x, y)
    (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = T
    t1 = m[a1, s(m[b2, c3], m[b3, c2])]
    t2 = m[a2, s(m[b1, c3], m[b3, c1])]
    t3 = m[a3, s(m[b1, c2], m[b2, c1])]
    return a[s(t1, t2), t3]


def affine_part(F, pts, L):
    T = frame_for_line(F, L)
    out = []
    for v in pts:
        w = [F.add[F.add[F.mul[T[i][0], v[0]], F.mul[T[i][1], v[1]]], F.mul[T[i][2], v[2]]] for i in range(3)]
        if w[2] == 0:
            continue
        iz = F.inv[w[2]]
        out.append((int(F.mul[w[0], iz]), int(F.mul[w[1], iz])))
    return out


def energy(F, A):
    q = F.q
    if F.r == 1:
        M = np.zeros((q, q))
        for x, y in A:
            M[x, y] = 1
        f = np.fft.fft2(M)
        return float(np.round(np.sum(np.abs(f) ** 4) / q ** 2))
    X = np.array([a[0] for a in A]); Y = np.array([a[1] for a in A])
    sx = F.add[X[:, None], X[None, :]].ravel(); sy = F.add[Y[:, None], Y[None, :]].ravel()
    cnt = np.bincount(sx * q + sy, minlength=q * q)
    return float((cnt.astype(np.int64) ** 2).sum())


def all_lines(F):
    q = F.q
    Ls = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
    return Ls


def profile(F, pts, lines=None):
    lines = lines or all_lines(F)
    res = []
    for L in lines:
        A = affine_part(F, pts, L)
        n = len(A)
        res.append((energy(F, A) / n ** 3, n, L))
    return res


def rand_pts(F, n, rng):
    q = F.q
    allp = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
    return rng.sample(allp, n)


def main():
    rng = random.Random(1)
    out = open(os.path.join(HERE, '..', 'out', 'energy.txt'), 'w')
    def log(*a):
        s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n'); out.flush()
    cases = []
    for (p, r) in [(3, 2), (3, 3)]:
        F = GF(p, r); Pl = Plane(F)
        for name, S in [('baer', baer(Pl)), ('hermitian', hermitian(Pl)), ('twograph', two_graph(Pl))]:
            ld = Pl.loads(S)
            if ld.min() == 0:   # add the blocking ideal point as in constructions.py
                Z = np.where(ld == 0)[0]
                common = np.where(Pl.inc[:, Z].all(axis=1))[0]
                if not len(common):
                    continue
                S = sorted(set(S) | {int(common[0])}); ld = Pl.loads(S)
            if ld.min() >= 1 and ld.max() <= 4:
                cases.append((F, '%s_q%d' % (name, F.q), [Pl.pts[i] for i in S], int(ld.max())))
    wit = [('results/q7_cap4.txt', 7), ('results/q11_cap4.txt', 11), ('results/q13_cap5.txt', 13),
           ('results/q17_cap5.txt', 17), ('results/q19_cap5.txt', 19),
           ('notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt', 41),
           ('notes/research/2026-12-11_sweep_p41_151/witnesses/p59_K7.txt', 59)]
    for path, p in wit:
        F = GF(p)
        pts = [tuple(int(c) % p for c in v) for v in read_witness(os.path.join(ROOT, path))]
        # verify loads
        P = np.array(pts)
        mx, mn = 0, 10 ** 9
        for L in all_lines(F):
            k = int((((P[:, 0] * L[0] + P[:, 1] * L[1] + P[:, 2] * L[2]) % p) == 0).sum())
            mx, mn = max(mx, k), min(mn, k)
        assert mn >= 1, path
        cases.append((F, 'witness_p%d' % p, pts, mx))
    log('# name q |S| cap | e_max e_median e_min (e = E(S\\l)/|A|^3 over all lines l) | random-set e_max e_median | ratio e_max/e_max(random) | best line')
    for F, name, pts, cap in cases:
        pr = profile(F, pts)
        es = sorted(x[0] for x in pr)
        best = max(pr)
        rr = profile(F, rand_pts(F, len(pts), rng))
        rs = sorted(x[0] for x in rr)
        log(name, F.q, len(pts), cap, '| %.4f %.4f %.4f | %.4f %.4f | %.2f |' % (es[-1], es[len(es) // 2], es[0], rs[-1], rs[len(rs) // 2], es[-1] / rs[-1]), best[2])
    out.close()


if __name__ == '__main__':
    main()
