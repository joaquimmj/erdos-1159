#!/usr/bin/env python3
"""Soundness test of the selector + order-encoded lex CNF of NOTE.md 6.3 (mk39i.py: gentomo build(selv, rank)) on
the real cap-4 sets of PG(2,7): normalise as in test_lex2.py (slope 0 = min orbit rep, slope 1 = min key, translated
to its class rep), then build with the set's own parameters, cfg slope 0, selectors: slope 1 over class reps with
orbit >= orbit(0), slopes >= 2 over vectors with orbit >= orbit(0), rank = key order; check the set is a model.
Negative control: drop the true slope-1 class rep from the slope-1 selector list -> must be rejected.
usage: test_sel.py [nframes]"""
import random, sys, os, itertools
from gentomo import build, model_of
from orbits import configs
from test_gentomo import read, norm, inv3, mul, cfg, rep, params, solve, REPO
from test_lex2 import normalise2, key, tcl

def main():
    nf = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    random.seed(7); ok = bad = 0; p = 7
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
            A = normalise2({(P[1], P[2]) for P in (mul(M, P, p) for P in S) if P != (0, 0, 1)}, p)
            cols, sizes, sp, pin, pout = params(A, p)
            r0, v1 = cfg(A, p, 0), cfg(A, p, 1)
            allv = {m: [v for v in configs(p, {k: n for k, n in sp[m].items() if n}) if rep(v, p) >= r0]
                    for m in range(1, p)}
            classes = sorted({tcl(v, p) for m in allv for v in allv[m]}, key=lambda v: key(v, p))
            cr = {c: n for n, c in enumerate(classes)}
            rank = {v: cr[tcl(v, p)] for m in allv for v in allv[m]}
            s1 = [v for v in allv[1] if v == tcl(v, p)]
            selv = {1: s1, **{m: allv[m] for m in range(2, p)}}
            good = solve(build(p, cols, sizes, sp, pin, pout, cfg={0: list(r0)}, selv=selv, rank=rank), model_of(A, p))
            selv[1] = [v for v in s1 if v != v1]
            neg = solve(build(p, cols, sizes, sp, pin, pout, cfg={0: list(r0)}, selv=selv, rank=rank), model_of(A, p))
            print(f, "|s1|", len(s1), "model ok" if good else "FAIL", "neg ok" if not neg else "NEG FAIL", flush=True)
            ok += good and not neg; bad += (not good) or neg
    print("passed", ok, "failed", bad); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
