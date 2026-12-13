"""Exact Galois norms of pencil spectra at primes (Proposition N of memo.md).

For a chart (line l at infinity) and a direction d on l, g_d(t) = affine load of the t-th line through d.
N_d = prod_{s=1}^{p-1} ghat_d(s) = Norm_{Q(zeta_p)/Q}(ghat_d(1)), an integer, computed exactly as the determinant
of multiplication by alpha = sum_t g(t) zeta^t on Z[zeta] (basis 1, zeta, ..., zeta^{p-2}).
Checked: N_d > 0 (g non-constant); N_d = |A|^{p-1} mod p; v_p(N_d) = j*(g_d) := least j in [0, p-2] with
sum_t g(t) t^j != 0 mod p (0^0 = 1).  Charts are chosen with p | |A| (|S| - load(l) = 0 mod p) when such lines
exist, so that j* > 0 can occur, plus the standard chart.
Also reported: log N_d / ((p-1)/2 log p) (log of the norm in units of the AM-GM ceiling ~ (p Var)^{(p-1)/2}).
Usage: python3 scripts/norms.py   (from the repository root; under 1 CPU-minute)."""
import sys, os, random, math
import numpy as np
import sympy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF
from sets import Plane, read_triples, from_triples, random_set, PRIME_WITNESSES


def mult_matrix(coeffs, p):
    """matrix of multiplication by sum_t c_t zeta^t on basis zeta^0..zeta^{p-2} (zeta^{p-1} = -sum_{i<p-1} zeta^i)."""
    n = p - 1
    M = [[0] * n for _ in range(n)]
    for col in range(n):                  # alpha * zeta^col
        v = [0] * p
        for t, c in enumerate(coeffs):
            v[(t + col) % p] += int(c)
        top = v[p - 1]
        for i in range(n):
            M[i][col] = v[i] - top
    return sympy.Matrix(M)


def jstar(g, p):
    t = np.arange(p, dtype=object)
    for j in range(p - 1):
        s = sum(int(g[x]) * pow(int(x), j, p) if not (x == 0 and j == 0) else int(g[x]) for x in range(p))
        if s % p:
            return j
    return None


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def chart_matrix(F, l):
    """a matrix M with third row = l (so the line l goes to z = 0), invertible."""
    p = F.q
    rows = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for a in rows:
        for b in rows:
            M = sympy.Matrix([a, b, list(l)])
            if M.det() % p:
                return [list(map(int, a)), list(map(int, b)), list(map(int, l))]
    raise ValueError


def directions(F, A):
    q = F.q
    xs = np.arange(q)
    out = []
    for m in range(q + 1):
        if m < q:
            g = np.array([A[xs, (m * xs + b) % q].sum() for b in range(q)])
        else:
            g = A.sum(1)
        out.append(g)
    return out


def run(name, Pl, S, rng, maxcharts=3):
    F = Pl.F
    p = F.q
    ld = Pl.loads(S)
    good = [j for j in range(Pl.n) if (len(S) - ld[j]) % p == 0]
    lines = [None] + rng.sample(good, min(maxcharts, len(good)))
    stats = dict(n=0, pos=0, cong=0, val=0, jpos=0, ratio=[])
    for l in lines:
        T = S if l is None else Pl.apply(chart_matrix(F, Pl.pts[l]), S)
        A, I = Pl.chart(T)
        a = int(A.sum())
        for g in directions(F, A):
            if (g == g[0]).all():
                continue
            N = int(mult_matrix(g, p).det(method="bareiss"))
            js = jstar(g, p)
            stats['n'] += 1
            stats['pos'] += int(N > 0)
            stats['cong'] += int((N - pow(a, p - 1)) % p == 0)
            stats['val'] += int(js is not None and vp(int(N), p) == js)
            stats['jpos'] += int(js is not None and js > 0)
            stats['ratio'].append(math.log(int(N)) / ((p - 1) / 2 * math.log(p)))
    r = stats['ratio']
    print(f"p={p:3d} {name:18s} |S|={len(S):3d} charts={len(lines)} directions={stats['n']:3d} N>0:{stats['pos']} "
          f"N=|A|^(p-1) mod p:{stats['cong']} v_p(N)=j*:{stats['val']} (j*>0 in {stats['jpos']}) "
          f"logN/((p-1)/2 log p): min {min(r):.3f} mean {np.mean(r):.3f}", flush=True)


def main():
    rng = random.Random(1159)
    for path, p, C in PRIME_WITNESSES:
        if p > 19:
            continue
        Pl = Plane(GF(p))
        S = from_triples(Pl, read_triples(path))
        run(f"witness cap{C}", Pl, S, rng)
        run("random same size", Pl, random_set(Pl, len(S), rng), rng)


if __name__ == '__main__':
    main()
