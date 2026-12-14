"""Wave 38, joint uncertainty over all pencils of one chart (and over random charts).

For a point set S of PG(2,q), q = p^r, and a chart (line at infinity), f = 1_A on F_q^2 (A = affine part),
fhat(xi) = sum_{x in A} psi(-Tr(xi.x)), psi(a) = exp(2 pi i a / p).
Reported per set (averaged / extremal over the charts used):
  Z_cone  : number of punctured radial lines F_q^* xi on which fhat vanishes identically (balanced directions)
  Z_iso   : number of zeros of fhat at xi != 0 not on such a line (Theorem Z: always 0 when q is prime)
  LU_ok   : Lemma U margin equals the formula  |supp h| - 2 + [sum h != 0]  on every non-constant direction
            (only meaningful at primes; at q = p^r the count of zero frequencies is reported instead)
  MOD0    : number of (affine line L, c in F_q^*) with A cap L nonempty and sum_{u in U} psi(Tr(c u)) = 0
            (modulated line sums; Lemma M: impossible unless p | |A cap L|)
  gap     : mean over radial lines without zeros of  log(mean |fhat|^2) - mean log |fhat|^2  (Jensen gap;
            complex-Gaussian value is Euler's gamma = 0.5772)
  orbmin  : min over Galois orbits (cosets s0 F_p^* inside a radial line) of sum log|fhat| / log p
            (the norm of an algebraic integer, >= 0 when nonzero; this is the integrality lower bound)
  orbmean : mean of the same quantity
  b_proj  : number of balanced flags (d, l) over the whole plane: all q lines through d other than l carry the
            same number of points of S off d (combinatorial, all charts at once)
Controls: uniformly random sets of the same size (not blocking).
Usage: python3 scripts/joint.py   (from the repository root; about 2 CPU-minutes)."""
import sys, os, random, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF, fourier
from sets import (Plane, read_triples, from_triples, baer, hermitian, two_graph, random_set,
                  local_search, PRIME_WITNESSES)

TOL = 1e-6


def radial_lines(F):
    q = F.q
    seen = np.zeros((q, q), dtype=bool)
    lines = []
    for u in range(q):
        for v in range(q):
            if (u, v) == (0, 0) or seen[u, v]:
                continue
            L = [(int(F.mul[s, u]), int(F.mul[s, v])) for s in range(1, q)]
            for a, b in L:
                seen[a, b] = True
            lines.append(L)          # L[s-1] = s * (u, v)
    return lines


def galois_orbits(F):
    """partition of F_q^* (as indices s-1) into cosets of F_p^* (F_p = {0..p-1} in this representation)."""
    q, p = F.q, F.p
    done = set()
    orbs = []
    for s in range(1, q):
        if s in done:
            continue
        o = sorted({int(F.mul[s, a]) for a in range(1, p)})
        done.update(o)
        orbs.append([x - 1 for x in o])
    return orbs


def chart_stats(F, A):
    q, p = F.q, F.p
    H = fourier(F, A)
    lines = radial_lines(F)
    orbs = galois_orbits(F)
    zc = zi = 0
    gaps = []
    orbvals = []
    lu_bad = 0
    lu_n = 0
    zero_freq_counts = []
    for L in lines:
        vals = np.array([H[a, b] for a, b in L])
        z = np.abs(vals) < TOL
        if z.all():
            zc += 1
            continue
        zi += int(z.sum())
        zero_freq_counts.append(int(z.sum()))
        if not z.any():
            m2 = np.abs(vals) ** 2
            gaps.append(math.log(m2.mean()) - np.log(m2).mean())
        for o in orbs:
            ov = np.abs(vals[o])
            if (ov > TOL).all():
                orbvals.append(np.log(ov).sum() / math.log(p))
    # Lemma U formula on the q+1 parallel classes of this chart (g = affine loads)
    if F.r == 1:
        xs = np.arange(q)
        for m in range(q + 1):
            if m < q:
                g = np.array([A[xs, (m * xs + b) % q].sum() for b in range(q)])
            else:
                g = A.sum(1)
            vals, cnt = np.unique(g, return_counts=True)
            mode = vals[np.argmax(cnt)]
            h = g - mode
            if not h.any():
                continue
            hh = np.fft.fft(h)
            margin = int((h != 0).sum()) + int((np.abs(hh) > TOL).sum()) - (q + 1)
            formula = int((h != 0).sum()) - 2 + int(h.sum() != 0)
            lu_n += 1
            lu_bad += int(margin != formula)
    return dict(zc=zc, zi=zi, gap=np.mean(gaps) if gaps else float('nan'),
                orbmin=min(orbvals) if orbvals else float('nan'),
                orbmean=float(np.mean(orbvals)) if orbvals else float('nan'),
                lu=(lu_n, lu_bad))


def modulated_zeros(F, A):
    """count (line, c) with A cap L != {} and sum_{u in U} psi(Tr(c u)) = 0; also the sizes |U| seen."""
    q, p = F.q, F.p
    xs = np.arange(q)
    cnt = 0
    sizes = set()
    trc = F.tr[F.mul]          # trc[c, u] = Tr(c u)
    for m in range(q + 1):
        for b in range(q):
            if m < q:
                ys = F.add[F.mul[m, xs], b]
                U = xs[A[xs, ys]]
            else:
                U = xs[A[b, xs]]
            if len(U) == 0:
                continue
            for c in range(1, q):
                h = np.bincount(trc[c, U], minlength=p)
                if (h == h[0]).all():
                    cnt += 1
                    sizes.add(len(U))
    return cnt, sorted(sizes)


def balanced_flags(Pl, S):
    ld = Pl.loads(S)
    inS = np.zeros(Pl.n, dtype=bool)
    inS[list(S)] = True
    b = 0
    for d in range(Pl.n):
        Ls = Pl.lines_through[d]
        g = ld[Ls] - int(inS[d])
        for j in range(len(Ls)):
            rest = np.delete(g, j)
            if (rest == rest[0]).all():
                b += 1
    return b


def analyse(name, Pl, S, rng, ncharts):
    F = Pl.F
    ld = Pl.loads(S)
    rows = []
    mods = []
    charts = [S] + [Pl.apply(Pl.random_matrix(rng), S) for _ in range(ncharts - 1)]
    for T in charts:
        A, I = Pl.chart(T)
        rows.append(chart_stats(F, A))
        mods.append(modulated_zeros(F, A))
    bf = balanced_flags(Pl, S)
    zc = sum(r['zc'] for r in rows)
    zi = sum(r['zi'] for r in rows)
    gap = np.nanmean([r['gap'] for r in rows])
    omin = np.nanmin([r['orbmin'] for r in rows])
    omean = np.nanmean([r['orbmean'] for r in rows])
    lun = sum(r['lu'][0] for r in rows)
    lub = sum(r['lu'][1] for r in rows)
    mz = sum(m[0] for m in mods)
    msz = sorted(set().union(*[set(m[1]) for m in mods]))
    print(f"q={F.q:4d} {name:22s} |S|={len(S):4d} loads {ld.min()}..{ld.max():2d} charts={len(charts)} "
          f"Z_cone={zc:3d} Z_iso={zi:5d} LU(formula ok)={lun - lub}/{lun} MOD0={mz:5d} sizes{msz} "
          f"gap={gap:.3f} orbmin={omin:.2f} orbmean={omean:.2f} b_proj={bf}", flush=True)


def main():
    rng = random.Random(38)
    nch = int(os.environ.get('NCHARTS', '4'))
    print("# columns: see module docstring; gamma = 0.5772")
    for path, p, C in PRIME_WITNESSES:
        Pl = Plane(GF(p))
        S = from_triples(Pl, read_triples(path))
        k = nch if p <= 41 else 2
        analyse(f"witness cap{C}", Pl, S, rng, k)
        for i in range(2 if p <= 41 else 1):
            analyse("random same size", Pl, random_set(Pl, len(S), rng), rng, k)
    F9 = GF(3, 2)
    Pl = Plane(F9)
    analyse("Baer subplane", Pl, baer(Pl), rng, nch)
    analyse("Hermitian unital", Pl, hermitian(Pl), rng, nch)
    for C, k in [(4, 20), (4, 22), (5, 30)]:
        S = None
        while S is None:
            S = local_search(Pl, C, k, rng, steps=40000)
        analyse(f"local search cap{C}", Pl, S, rng, nch)
    for i in range(3):
        analyse("random size 22", Pl, random_set(Pl, 22, rng), rng, nch)
    F27 = GF(3, 3)
    Pl = Plane(F27)
    analyse("two-graph + 1", Pl, two_graph(Pl), rng, nch)
    for C, k in [(6, 80), (6, 95)]:
        S = None
        while S is None:
            S = local_search(Pl, C, k, rng, steps=40000)
        analyse(f"local search cap{C}", Pl, S, rng, nch)
    for i in range(2):
        analyse("random size 80", Pl, random_set(Pl, 80, rng), rng, nch)


if __name__ == '__main__':
    main()
