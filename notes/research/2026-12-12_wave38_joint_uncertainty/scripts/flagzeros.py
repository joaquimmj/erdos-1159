"""All-flag version of the zero census (every chart at once).

For each flag (d, l) of PG(2,q): the q lines through d other than l, parametrised affinely by t in F_q
(line_t = <d, B + t A>, A = l meet m, B on m, m a line not through d; the same parametrisation as
wave-30 uncert.py), g(t) = |S cap line_t| - [d in S].  ghat(s) = sum_t g(t) psi(Tr(s t)), s in F_q^*.
ghat(s) is the 2D transform of the affine part of S in the chart l, on the radial line belonging to d.
Counts:
  const   flags with g constant (ghat = 0 on all of F_q^*: a cone of zeros, 'balanced flag')
  partial flags with 0 < #{s in F_q^* : ghat(s) = 0} < q-1   (Theorem Z: none when q is prime)
  zeros   total number of such isolated zeros
  LUviol  flags violating |supp h| + |supp hhat| >= q+1 for h = g - mode (Lemma U, wave 30)
  LUmin   minimum Lemma U margin
Usage: python3 scripts/flagzeros.py   (from the repository root; about 1 CPU-minute).
       python3 scripts/flagzeros.py --extra   (the two extra q = 27 random controls, random.Random(5); added after review)"""
import sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF
from sets import (Plane, read_triples, from_triples, baer, hermitian, two_graph, random_set,
                  local_search, PRIME_WITNESSES)

TOL = 1e-7


def cross(F, u, v):
    m, a, ng = F.mul, F.add, F.neg
    s = lambda x, y: a[x, ng[y]]
    return (s(m[u[1], v[2]], m[u[2], v[1]]), s(m[u[2], v[0]], m[u[0], v[2]]), s(m[u[0], v[1]], m[u[1], v[0]]))


def census(Pl, S):
    F = Pl.F
    q, p = F.q, F.p
    ld = Pl.loads(S)
    inS = np.zeros(Pl.n, dtype=bool)
    inS[list(S)] = True
    chi = np.exp(2j * np.pi * F.tr[F.mul] / p)       # chi[s, t]
    const = partial = zeros = viol = 0
    lumin = None
    for d in range(Pl.n):
        D = Pl.pts[d]
        mj = next(k for k in range(Pl.n) if not Pl.inc[d, k])
        for j in Pl.lines_through[d]:
            A = Pl.norm(cross(F, Pl.pts[j], Pl.pts[mj]))
            B = next(Pl.pts[i] for i in Pl.points_on[mj] if Pl.pts[i] != A)
            g = np.zeros(q, dtype=np.int64)
            for t in range(q):
                X = tuple(int(F.add[B[k], F.mul[t, A[k]]]) for k in range(3))
                L = Pl.idx[Pl.norm(cross(F, D, X))]
                g[t] = ld[L] - int(inS[d])
            if (g == g[0]).all():
                const += 1
                continue
            gh = chi @ g
            z = int((np.abs(gh[1:]) < TOL).sum())
            if z:
                partial += 1
                zeros += z
            vals, cnt = np.unique(g, return_counts=True)
            h = g - vals[np.argmax(cnt)]
            hh = chi @ h
            mg = int((h != 0).sum()) + int((np.abs(hh) > TOL).sum()) - (q + 1)
            viol += int(mg < 0)
            lumin = mg if lumin is None else min(lumin, mg)
    return const, partial, zeros, viol, lumin


def report(name, Pl, S):
    ld = Pl.loads(S)
    c, pa, z, v, m = census(Pl, S)
    nflags = Pl.n * (Pl.F.q + 1)
    print(f"q={Pl.F.q:3d} {name:22s} |S|={len(S):4d} loads {ld.min()}..{ld.max():2d} flags={nflags:6d} "
          f"const={c:4d} partial={pa:5d} isolated_zeros={z:6d} LUviol={v:4d} LUmin={m}", flush=True)


def main():
    rng = random.Random(3838)
    for path, p, C in PRIME_WITNESSES:
        if p > 31:
            continue
        Pl = Plane(GF(p))
        S = from_triples(Pl, read_triples(path))
        report(f"witness cap{C}", Pl, S)
        report("random same size", Pl, random_set(Pl, len(S), rng))
    Pl = Plane(GF(3, 2))
    report("Baer subplane", Pl, baer(Pl))
    report("Hermitian unital", Pl, hermitian(Pl))
    for C, k in [(4, 20), (4, 22), (5, 30)]:
        S = None
        while S is None:
            S = local_search(Pl, C, k, rng, steps=40000)
        report(f"local search cap{C}", Pl, S)
    for i in range(3):
        report("random size 22", Pl, random_set(Pl, 22, rng))
    Pl = Plane(GF(3, 3))
    report("two-graph + 1", Pl, two_graph(Pl))
    S = None
    while S is None:
        S = local_search(Pl, 6, 80, rng, steps=40000)
    report("local search cap6", Pl, S)
    report("random size 80", Pl, random_set(Pl, 80, rng))


def extra():
    rng = random.Random(5)
    Pl = Plane(GF(3, 3))
    for i in range(2):
        report("random size 80 (seed 5)", Pl, random_set(Pl, 80, rng))


if __name__ == '__main__':
    if '--extra' in sys.argv:
        extra()
    else:
        main()
