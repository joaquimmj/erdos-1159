#!/usr/bin/env python3
"""Soundness test of the double-lex normalisation of NOTE.md 3.6 (mk39L.py) on real cap-4 sets of PG(2,7):
key(v) = (orbit rep of v under c -> beta c + delta, lex-min translate of v). Normalise: slope with minimal orbit
-> slope 0 (shear), rep (b -> beta b + delta); slope m != 0 with minimal key -> slope 1 ((a,b) -> (a/m... i.e. alpha
scaling), lex-min translate ((a,b) -> (a + gamma, b)). Then build the CNF with the set's own parameters, cfg of
slopes 0 and 1 and all forbids (orbit < orbit(0) on slopes >= 1; key < key(1) on slopes >= 2) and check the set is a
model (CaDiCaL). Also asserts the forbids directly on the set.  usage: test_lex2.py [nframes]"""
import random, sys, os, itertools
from gentomo import build, model_of
from orbits import configs, image
from test_gentomo import read, norm, inv3, mul, cfg, rep, params, solve, REPO

def tcl(v, p): return min(tuple(v[(c + g) % p] for c in range(p)) for g in range(p))
def key(v, p): return (rep(v, p), tcl(v, p))

def normalise2(A, p):
    m0 = min(range(p), key=lambda m: rep(cfg(A, p, m), p))
    A = {(a, (b - m0 * a) % p) for a, b in A}
    v = cfg(A, p, 0); r = rep(v, p)
    beta, delta = next((b, d) for b in range(1, p) for d in range(p) if image(v, b, d, p) == r)
    A = {(a, (beta * b + delta) % p) for a, b in A}
    m1 = min(range(1, p), key=lambda m: key(cfg(A, p, m), p))
    A = {(m1 * a % p, b) for a, b in A}                                  # slope m1 -> slope 1
    v1 = cfg(A, p, 1); t = tcl(v1, p)
    g = next(g for g in range(p) if tuple(v1[(c + g) % p] for c in range(p)) == t)  # (a,b)->(a+g,b): new(c) = old(c+g)
    A = {((a + g) % p, b) for a, b in A}
    assert cfg(A, p, 0) == r and cfg(A, p, 1) == t
    return A

def main():
    nf = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    random.seed(5); ok = bad = 0; p = 7
    for f in sorted(os.listdir(f"{REPO}/results/test_sets")):
        S = read(f"{REPO}/results/test_sets/{f}", p)
        pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
        on = lambda L, P: sum(x * y for x, y in zip(L, P)) % p == 0
        tg = lambda P0: [L for L in pts if on(L, P0) and sum(1 for Q in S if on(L, Q)) == 1]
        for _ in range(nf):
            P0 = random.choice([P for P in sorted(S) if tg(P)]); L0 = random.choice(tg(P0))
            Q = random.choice([P for P in pts if P != P0 and on(L0, P)])
            e1 = random.choice([P for P in pts if not on(L0, P)])
            M = inv3([[e1[r], Q[r], P0[r]] for r in range(3)], p)
            A = {(P[1], P[2]) for P in (mul(M, P, p) for P in S) if P != (0, 0, 1)}
            A = normalise2(A, p)
            cols, sizes, sp, pin, pout = params(A, p)
            r0, v1 = cfg(A, p, 0), cfg(A, p, 1)
            forbid = []
            for m in range(1, p):
                for v in configs(p, {k: n for k, n in sp[m].items() if n}):
                    if rep(v, p) < r0 or (m >= 2 and key(v, p) < key(v1, p)): forbid.append((m, v))
            assert all(cfg(A, p, m) != v for m, v in forbid)
            good = solve(build(p, cols, sizes, sp, pin, pout, cfg={0: list(r0), 1: list(v1)}, forbid=forbid),
                         model_of(A, p))
            print(f, "nforbid", len(forbid), "model ok" if good else "FAIL", flush=True)
            ok += good; bad += not good
    print("passed", ok, "failed", bad); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
