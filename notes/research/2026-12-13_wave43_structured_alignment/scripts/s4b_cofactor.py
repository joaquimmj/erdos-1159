"""s4b: alignment with k-th-power cofactors (u_m <= 1, as W40 variant 1) on the structured witness sets with low-degree
clean directions (p = 37, 41 cap-5 sets) and on all lines of the s5 examples' secant line, versus the null model.
Target degree d0 (<= 0.3p): directions with d_m = d0 (u = 0) or d_m = d0 - k (u = 1, F_m = E_m (X - r_m)^k, r_m free).
Exact over the level-1 polynomial P1 (all p^2 affine maps), then max_fit on levels >= 2 (base-trial budget).
Output: ../data/s4b_cofactor.json"""
import os, sys, json, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp
from s4_witness_alignment import SETS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def cof_search(dd, p, k, d0, budget=4000):
    U = [m for m in dd if dd[m]['d'] in (d0, d0 - k)]
    if len(U) < 3:
        return len(U)
    kinv = pow(k, p - 2, p)
    best = 2
    for a in range(p):
        for b in range(p):
            items = []
            for m in U:
                E = dd[m]['co']; P = (a + b * m) % p
                c1 = E[1] if len(E) > 1 else 0
                if dd[m]['d'] == d0:
                    if c1 % p == P:
                        items.append((m, E))
                else:
                    r = (c1 - P) * kinv % p
                    F = E
                    for _ in range(k):
                        F = F + [0]
                        F = [F[0]] + [(F[i] - r * F[i - 1]) % p for i in range(1, len(F))]
                    items.append((m, F))
            if len(items) > best:
                sz, _ = pgp.max_fit(items, 2, d0, p, floor=best, budget=[budget])
                best = max(best, sz)
    return best


def main():
    rng = random.Random(5)
    res = {}
    for label, p, path, C in SETS:
        if p > 43:
            continue
        t0 = time.time()
        G = pgp.PG(p); S = pgp.read_coords(path, G); k = C - 1; Sset = set(S)
        rows = []
        lines = [l for l in range(G.N) if any(x in Sset for x in G.line_points(G.pts[l]))]
        for l in rng.sample(lines, 12):
            V = next(x for x in G.line_points(G.pts[l]) if x in Sset)
            D = pgp.pencil_data(G, S, G.pts[l], V, C)
            dd = {}
            for m, cnt in D['n'].items():
                if D['clean'][m]:
                    roots = pgp.defect(cnt, k, p)
                    dd[m] = dict(co=pgp.poly_from_roots(roots, p), d=len(roots), cnt=cnt)
            for d0 in range(k, int(0.3 * p) + 1):
                if not any(v['d'] == d0 - k for v in dd.values()):
                    continue
                real = cof_search(dd, p, k, d0)
                for m in dd:
                    prof = sorted(((int(x) - 1) % k for x in dd[m]['cnt']), reverse=True)
                    prof = [x for x in prof if x]
                    cs = rng.sample(range(p), len(prof))
                    dd[m]['co'] = pgp.poly_from_roots(sum(([c] * x for c, x in zip(cs, prof)), []), p)
                null = cof_search(dd, p, k, d0)
                rows.append(dict(l=l, d0=d0, e=D['e'], real=real, null=null,
                                 a2star=round(pgp.a2star(p, D['e'], k, d0, 0), 2)))
                break
        res[label] = rows
        print(label, 'lines with a u<=1 target:', len(rows), 'max real/null:',
              max((r['real'] for r in rows), default=0), '/', max((r['null'] for r in rows), default=0),
              '%.0fs' % (time.time() - t0), flush=True)
    json.dump(res, open(os.path.join(OUT, 's4b_cofactor.json'), 'w'))


if __name__ == '__main__':
    main()
