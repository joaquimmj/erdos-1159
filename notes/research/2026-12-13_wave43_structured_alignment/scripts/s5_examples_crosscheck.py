"""s5: independent cross-check of s3/s3b on actual point sets of PG(2,p), through the generic pencil/alignment code
(pgp.pencil_data + exact max_fit over ALL clean directions of the secant line, not only one orbit).
(a) the split-torus sets of s3 with a clean direction class (p = 29, 31);
(b) for each p <= 47, the D-family sets of s3b whose clean aligned orbit has the largest ratio |orbit| / A2*,
    and a few with the smallest e.
Reports: clean directions, defect degrees, exact largest aligned M' (all clean directions of the line), A2*.
Output: ../data/s5_examples_crosscheck.json"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def build(p, R_half=(), R_full=(), O=False, ideal=('X', 'Z')):
    """affine (x, z) <-> projective (x, 1, z); l = {y = 0}; X_inf = (1,0,0), Z_inf = (0,0,1)."""
    G = pgp.PG(p)
    sq = set(x * x % p for x in range(1, p))
    S = set()
    for c in R_full:
        for x in range(1, p):
            S.add(G.index([x, 1, c * pow(x, p - 2, p) % p]))
    for c, cls in R_half:
        for x in range(1, p):
            if (x in sq) == cls:
                S.add(G.index([x, 1, c * pow(x, p - 2, p) % p]))
    if O:
        S.add(G.index([0, 1, 0]))
    if 'X' in ideal:
        S.add(G.index([1, 0, 0]))
    if 'Z' in ideal:
        S.add(G.index([0, 0, 1]))
    return G, sorted(S)


def check(G, S, C=4):
    p = G.p; k = C - 1
    l = (0, 1, 0); V = G.index([1, 0, 0])
    D = pgp.pencil_data(G, S, l, V, C)
    dd = {}
    for m, cnt in D['n'].items():
        if D['clean'][m]:
            roots = pgp.defect(cnt, k, p)
            dd[m] = (pgp.poly_from_roots(roots, p), len(roots), pgp.rho(cnt, k))
    out = dict(p=p, s=len(S), e=D['e'], nclean=len(dd), d_hist={}, best=None)
    for m, (co, d, r) in dd.items():
        out['d_hist'][d] = out['d_hist'].get(d, 0) + 1
    best = (0, None, None)
    for d0 in sorted(out['d_hist']):
        items = [(m, dd[m][0]) for m in dd if dd[m][1] == d0]
        sz, ss = pgp.max_fit(items, 1, d0, p)
        if sz > best[0]:
            rb = float(np.mean([dd[m][2] for m, _ in ss]))
            best = (sz, d0, round(pgp.a2star(p, D['e'], k, d0, rb), 2))
    out['best'] = best
    ld = G.loads(S)
    out['global_loads'] = [int(ld.min()), int(ld.max())]
    return out


def main():
    res = {}
    s3 = json.load(open(os.path.join(OUT, 's3_split_torus.json')))
    for p in ('29', '31'):
        for cf in s3[p]['clean_found']:
            G, S = build(int(p), R_full=cf['R'], O=bool(cf['O']))
            r = check(G, S); r['family'] = 'split torus'; r['R'] = cf['R']; r['O'] = cf['O']
            res.setdefault(p, []).append(r)
            print(p, 'split torus', cf['R'], r)
    s3b = json.load(open(os.path.join(OUT, 's3b_dihedral_halftorus.json')))
    sq = lambda p: set(x * x % p for x in range(1, p))
    for p, summ in s3b.items():
        if not summ['top_ratio']:
            continue
        P = int(p)
        pick = summ['top_ratio'][:2] + summ['lowest_e'][:2]
        for row in pick:
            halves, fulls = [], []
            # recover square class of each half from s3b orbit order: halves listed (True, False) per square c;
            # s3b stores only (kind, c); rebuild both possibilities and keep the one reproducing the clean orbit.
            comb = row['comb']
            hs = [c for kind, c in comb if kind == 'half']
            fl = [c for kind, c in comb if kind == 'full']
            found = None
            for mask in range(2 ** len(hs)):
                R_half = [(c, bool((mask >> i) & 1)) for i, c in enumerate(hs)]
                if len(set(R_half)) < len(R_half):
                    continue
                G, S = build(P, R_half=R_half, R_full=fl, O=bool(row['O']))
                r = check(G, S)
                if r['e'] == row['e'] and r['nclean'] >= row['orbit']:
                    found = r; found['R_half'] = R_half; break
            if found is None:
                continue
            found['family'] = 'dihedral half-torus'; found['s3b_row'] = row
            res.setdefault(p, []).append(found)
            print(p, 'D', row['e'], 'orbit', row['orbit'], 'd0', row['d0'], 'A2*', row['a2star'], '->', found['nclean'],
                  found['d_hist'], found['best'], found['global_loads'])
    json.dump(res, open(os.path.join(OUT, 's5_examples_crosscheck.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
