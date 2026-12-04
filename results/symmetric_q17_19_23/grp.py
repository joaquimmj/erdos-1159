#!/usr/bin/env python3
"""Two-generator subgroups H = <A, X> of PGL(3,q): A a cyclic-class representative (cyc.py output), X a random
element of the normalizer N(<A>) (solutions of X A = mu A^k X, gcd(k,d)=1, invertible). This produces
abelian (X in the centralizer) and metacyclic / dihedral-type groups containing <A>, of non-prime order.
H is kept if |H| <= maxorder; one H per invariant key (|H|, point-orbit sizes, line-orbit sizes).
Each kept H goes to gsat.solve (orbit SAT; SAT -> verify.py, UNSAT -> drat-trim).
This is a SEARCH: the groups are a random sample, not a classification.
usage: grp.py classes.jsonl q dlist samples timeout maxorder seed outdir   (dlist e.g. 2,3,4,6)
"""
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'q13_symmetric'))
import gsat
from classes import nullspace, mat_pow

def norm_spaces(A, q, d):
    sp = []
    for k in range(1, d + 1):
        if math.gcd(k, d) != 1: continue
        Ak = mat_pow(tuple(map(tuple, A)), k, q)
        for mu in range(1, q):
            rows = []
            for i in range(3):
                for j in range(3):
                    row = [0] * 9
                    for t in range(3):
                        row[3 * i + t] += A[t][j]
                        row[3 * t + j] -= mu * Ak[i][t]
                    rows.append([x % q for x in row])
            B = nullspace(rows, q)
            if B: sp.append(B)
    return sp

def det(X):
    return (X[0] * (X[4] * X[8] - X[5] * X[7]) - X[1] * (X[3] * X[8] - X[5] * X[6]) + X[2] * (X[3] * X[7] - X[4] * X[6]))

def main():
    f, q, dl, ns, T, maxo, seed, od = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')], \
        int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
    rnd = random.Random(seed); keys = set()
    for ci, l in enumerate(open(f)):
        c = json.loads(l)
        if c['d'] not in dl: continue
        A = c['A']; sp = norm_spaces(A, q, c['d'])
        for s in range(ns):
            B = rnd.choice(sp)
            for _ in range(50):
                X = [sum(rnd.randrange(q) * b[i] for b in B) % q for i in range(9)]
                if det(X) % q: break
            else: continue   # this (mu,k) space may contain no invertible matrix
            Xm = tuple(tuple(X[3 * r:3 * r + 3]) for r in range(3))
            px = gsat.ptperm(Xm, q); ox = 1; seen = [False] * len(px)
            for i in range(len(px)):
                if not seen[i]:
                    n = 0; j = i
                    while not seen[j]: seen[j] = True; j = px[j]; n += 1
                    ox = ox * n // math.gcd(ox, n)
            es = [e for e in range(2, 25) if ox % e == 0]
            if not es: continue
            e = rnd.choice(es)
            Xm = mat_pow(Xm, ox // e, q)          # X^(ox/e) has projective order e
            gens = [tuple(map(tuple, A)), Xm]
            pp = [gsat.ptperm(g, q) for g in gens]
            o = gsat.group_order(pp, maxo)
            if o is None or o == c['d']: continue
            plab, npo = gsat.orbits(pp, len(pp[0]))
            lp = [gsat.lineperm(p, q) for p in pp]
            llab, nlo = gsat.orbits(lp, len(pp[0]))
            key = (o, tuple(sorted(plab.count(i) for i in range(npo))), tuple(sorted(llab.count(i) for i in range(nlo))))
            if key in keys: continue
            keys.add(key)
            r = gsat.solve(q, 4, gens, T, tag=f'q{q}_c{ci:03d}_d{c["d"]}_s{s}', outdir=od)
            r['class_index'] = ci; r['d'] = c['d']
            print(json.dumps(r), flush=True)

if __name__ == '__main__':
    main()
