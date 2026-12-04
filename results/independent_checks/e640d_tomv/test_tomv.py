#!/usr/bin/env python3
"""tomv against brute force on AG(2,5): norm=0 exact solution sets; norm=1 solution sets up to translation b -> b+d.
Also job splitting (J/NJ) partitions the output."""
import random, sys
from test_brute import brute
from enc import sizes_of
from tomv_io import tomv
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
p = 5; tot = ne = 0
tr = lambda A, d: frozenset((a, (b + d) % p) for a, b in A)
for it in range(60):
    col = [rng.randint(1, 4) for _ in range(p)]
    rand_set = lambda: [(a, b) for a in range(p) for b in rng.sample(range(p), col[a])]
    _, t1 = sizes_of(rand_set(), p)
    spec = []
    for m in range(p):
        L = {sizes_of(rand_set(), p)[1][m] for _ in range(rng.randint(1, 3))}
        if rng.random() < 0.7: L.add(t1[m])
        spec.append(sorted(L))
    b = brute(p, col, spec)
    s0, _ = tomv(p, col, spec, 0)
    assert s0 == b, ("norm0", it, len(b), len(s0))
    parts = [tomv(p, col, spec, 0, (j, 3))[0] for j in range(3)]
    assert set().union(*parts) == b and sum(map(len, parts)) == len(b), "split"
    if sum(col) % p:
        s1, _ = tomv(p, col, spec, 1)
        assert {tr(A, d) for A in s1 for d in range(p)} == b, ("norm1", it)
        assert len(s1) * p == len(b)          # translation acts freely when p does not divide |A|
    tot += 1; ne += bool(b)
print(f"tomv == brute on {tot}/{tot} AG(2,{p}) instances ({ne} with solutions), split and norm checks passed")
