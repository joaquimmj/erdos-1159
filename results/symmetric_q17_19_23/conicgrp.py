#!/usr/bin/env python3
"""Subgroups of the conic stabilizer PGL(2,q) < PGL(3,q) (symmetric-square embedding, conic xz = y^2):
random 2-generator subgroups <g,h> with g,h of small projective order (dihedral, A4, S4, A5, Borel-type ...).
Kept if |H| <= maxorder, one per invariant key (|H|, point-orbit sizes, line-orbit sizes); each goes to gsat.solve.
A SEARCH over a random sample, not a classification.
usage: conicgrp.py q samples timeout maxorder seed outdir
"""
import sys, os, json, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gsat

def emb(M, q):
    a, b, c, d = M
    return ((a * a % q, 2 * a * b % q, b * b % q), (a * c % q, (a * d + b * c) % q, b * d % q), (c * c % q, 2 * c * d % q, d * d % q))

def order2(M, q, cap=10**6):
    a, b, c, d = M; A = (a, b, c, d); k = 1
    while not (A[1] == 0 and A[2] == 0 and A[0] == A[3]):
        A = ((A[0] * a + A[1] * c) % q, (A[0] * b + A[1] * d) % q, (A[2] * a + A[3] * c) % q, (A[2] * b + A[3] * d) % q); k += 1
        if k > cap: return None
    return k

def main():
    q, ns, T, maxo, seed, od = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    rnd = random.Random(seed); keys = set()
    def rand_small():
        while True:
            M = tuple(rnd.randrange(q) for _ in range(4))
            if (M[0] * M[3] - M[1] * M[2]) % q == 0: continue
            o = order2(M, q)
            if o and o > 1 and o <= 2 * q + 2: return M, o
    for s in range(ns):
        (g, og), (h, oh) = rand_small(), rand_small()
        gens = [emb(g, q), emb(h, q)]
        pp = [gsat.ptperm(A, q) for A in gens]
        o = gsat.group_order(pp, maxo)
        if o is None: continue
        plab, npo = gsat.orbits(pp, len(pp[0]))
        llab, nlo = gsat.orbits([gsat.lineperm(p, q) for p in pp], len(pp[0]))
        key = (o, tuple(sorted(plab.count(i) for i in range(npo))), tuple(sorted(llab.count(i) for i in range(nlo))))
        if key in keys: continue
        keys.add(key)
        r = gsat.solve(q, 4, gens, T, tag=f'conic_q{q}_s{s}', outdir=od)
        r['gen_orders'] = [og, oh]
        print(json.dumps(r), flush=True)

if __name__ == '__main__':
    main()
