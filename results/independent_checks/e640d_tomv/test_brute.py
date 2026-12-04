#!/usr/bin/env python3
"""AG(2,p) small p: model count of enc.build (pysat enumeration on the x vars) == brute-force count."""
import itertools, random, sys
from pysat.solvers import Solver
from enc import build, sizes_of

def typ_ok(A, p, col, types):
    if not types: return True
    off, K, T, tan = types
    n = lambda m, c: sum(1 for (a, b) in A if (b - m * a - c) % p == 0)
    if sum(1 for m in range(p) for c in range(p) if n(m, c) + off[m] == 4) != T: return False
    for (a, b) in A:
        sz = [col[a]] + [n(m, (b - m * a) % p) + off[m] for m in range(p)]
        if sz.count(4) > K or (tan and sz.count(1) < 1): return False
    return True

def brute(p, col, spec, types=None):
    cols = [list(itertools.combinations(range(p), c)) for c in col]
    sols = set()
    for pick in itertools.product(*cols):
        A = [(a, b) for a in range(p) for b in pick[a]]
        c2, sp = sizes_of(A, p)
        if all(sp[m] in spec[m] for m in range(p)) and typ_ok(A, p, col, types): sols.add(frozenset(A))
    return sols

def enum(p, col, spec, types=None):
    s, X = build(p, col, spec, types)
    sols = set()
    with Solver(name="cadical195", bootstrap_with=s.cl) as S:
        while S.solve():
            M = set(l for l in S.get_model() if l > 0)
            A = frozenset(k for k, v in X.items() if v in M)
            sols.add(A)
            S.add_clause([-X[k] if k in A else X[k] for k in X])
    return sols

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    p = 5; tot = nonempty = 0
    for it in range(40):
        col = [rng.randint(1, 4) for _ in range(p)]
        rand_set = lambda: [(a, b) for a in range(p) for b in rng.sample(range(p), col[a])]
        _, t1 = sizes_of(rand_set(), p)
        spec = []
        for m in range(p):
            L = {sizes_of(rand_set(), p)[1][m] for _ in range(rng.randint(1, 3))}
            if rng.random() < 0.6: L.add(t1[m])
            spec.append(sorted(L))
        types = None
        if it % 2:      # point-type constraints with random K, T (T from a brute solution when there is one)
            off = [1, 1] + [0] * (p - 2); bs = sorted(brute(p, col, spec), key=sorted)
            n = lambda A, m, c: sum(1 for (a, b) in A if (b - m * a - c) % p == 0)
            T = sum(1 for m in range(p) for c in range(p) if n(bs[0], m, c) + off[m] == 4) if bs else rng.randint(0, 6)
            A0 = bs[0] if bs else []
            kmax = max([[col[a]] + [n(A0, m, (b - m * a) % p) + off[m] for m in range(p)]].count(4) for (a, b) in A0) if A0 else 2
            kmax = max(([col[a]] + [n(A0, m, (b - m * a) % p) + off[m] for m in range(p)]).count(4) for (a, b) in A0) if A0 else 2
            types = (off, rng.choice([kmax, kmax, kmax - 1]), T, it % 4 == 3)
        b, e = brute(p, col, spec, types), enum(p, col, spec, types)
        assert b == e, (col, spec, len(b), len(e))
        tot += 1; nonempty += bool(b)
        print(it, col, types, "sols", len(b))
    print(f"brute == enc on {tot}/{tot} AG(2,{p}) instances ({nonempty} with solutions)")
