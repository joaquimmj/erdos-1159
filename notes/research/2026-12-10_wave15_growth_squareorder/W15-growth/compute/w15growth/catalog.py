"""Catalogue of subgroup specs of PGL(3,p) (cyclic semisimple classes + normaliser-type extensions + exceptional)."""
import itertools, math
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def split_cyclic(p, n):
    """conjugacy classes of cyclic subgroups of order n of the diagonal torus (n | p-1), as (s,t)."""
    seen = set(); out = []
    for s in range(n):
        for t in range(n):
            if math.gcd(math.gcd(s, t), n) != 1: continue
            G = set()
            for k in range(n):
                tr = (k*s % n, k*t % n, 0)
                G.add(tr)
            # canonical: normalise triple up to shift and permutation
            def canon(G):
                best = None
                for perm in itertools.permutations(range(3)):
                    H = sorted(tuple((tr[perm[0]] - tr[perm[2]]) % n for _ in [0]) + ((tr[perm[1]] - tr[perm[2]]) % n,) for tr in G)
                    H = tuple(H)
                    if best is None or H < best: best = H
                return best
            c = canon(G)
            if c in seen: continue
            # also group generated same as other generator -> same set G -> same canon
            seen.add(c); out.append((s, t))
    return out
def catalog(p, nmin=2, nmax=60):
    N = p*p+p+1; specs = []
    for n in divisors(p-1):
        if nmin <= n <= nmax:
            for s, t in split_cyclic(p, n): specs.append((n, f'diag:{n}:{s}:{t}'))
    for n in divisors(p*p-1):
        if nmin <= n <= nmax and (p-1) % n:
            specs.append((n, f'ns:{n}'))
            specs.append((2*n, f'nsf:{n}'))
    for n in divisors(N):
        if n > 1 and nmin <= n <= nmax: specs.append((n, f'singer:{n}:0'))
        if n > 1 and nmin <= 3*n <= nmax: specs.append((3*n, f'singer:{n}:1'))
    for m in divisors(p-1):
        if m > 1 and nmin <= 3*m*m <= nmax: specs.append((3*m*m, f'toruscyc:{m}'))
        if m > 1 and nmin <= 6*m*m <= nmax: specs.append((6*m*m, f'torus:{m}'))
    for m in divisors(p-1):
        if m > 1 and nmin <= 2*m <= nmax: specs.append((2*m, f'csd:{m}'))
    for m in divisors(p+1):
        if m > 1 and nmin <= 2*m <= nmax: specs.append((2*m, f'cnd:{m}'))
    for nm, o in [('tetra', 12), ('octa', 24), ('icosa', 60), ('klein', 168), ('hesse', 216), ('hesse_sub', 36)]:
        if nmin <= o <= nmax: specs.append((o, nm))
    specs.append((2*2, 'diag:2:1:0+diag:2:0:1'))
    return specs
if __name__ == '__main__':
    import sys; p = int(sys.argv[1])
    for o, s in catalog(p, int(sys.argv[2]), int(sys.argv[3])): print(o, s)
