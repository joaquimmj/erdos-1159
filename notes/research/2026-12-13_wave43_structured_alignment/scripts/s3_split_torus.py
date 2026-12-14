"""s3: the only family with automatic alignment on (p-1)/2 directions: sets invariant under the full split conic
torus T = {diag(t, 1/t)} (= kr:2 = Sym^2 of the split torus of PGL(2,p)), line l = the secant of the two fixed conic
points.  Affine chart (x, z), l at infinity; T-orbits: O, the two axes minus O (orbits of size p-1, excluded since a
line would carry p-1 points), and the hyperbolas H_c: xz = c.  So S = [O] + union_{c in R} H_c + (subset of the two
fixed points of l), and the horizontal lines z = kappa carry |R| + [X_inf in S] points, so |R| <= 4.
Load of z = mu x + kappa (mu != 0): sum_{c in R} (1 + chi(kappa^2 + 4 mu c)) + [kappa = 0][O in S].
A direction mu is clean iff 1 <= load <= 4 for all kappa; this depends only on the square class of mu.
(a) exhaustive over R (|R| <= 4, up to scaling), both classes, O in S or not: number of clean direction classes,
    and the least number of violating kappa (how close the family comes);
(b) A2* threshold table for M' = one class ((p-1)/2 directions, automatically aligned by Prop S2).
Output: ../data/s3_split_torus.json"""
import os, sys, json, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def chi_table(p):
    ch = np.zeros(p, dtype=np.int64)
    sq = set(x * x % p for x in range(1, p))
    for x in range(1, p):
        ch[x] = 1 if x in sq else -1
    return ch


def run(p):
    ch = chi_table(p)
    nonsq = next(x for x in range(2, p) if ch[x] == -1)
    kap = np.arange(p)
    out = dict(p=p, clean_found=[], best_violations=None)
    best = (10 ** 9, None)
    for mu in (1, nonsq):
        # T[c, kappa] = 1 + chi(kappa^2 + 4 mu c)
        c = np.arange(1, p)
        T = 1 + ch[(kap[None, :] ** 2 + 4 * mu * c[:, None]) % p]   # (p-1, p), row c-1
        for k in range(1, 5):
            for rest in itertools.combinations(range(2, p), k - 1):
                R = (1,) + rest
                load = T[[r - 1 for r in R]].sum(0)
                for Oin in (0, 1):
                    ld = load.copy(); ld[0] += Oin
                    viol = int(((ld < 1) | (ld > 4)).sum())
                    if viol < best[0]:
                        best = (viol, dict(mu=mu, R=list(R), O=Oin))
                    if viol == 0:
                        out['clean_found'].append(dict(mu=mu, R=list(R), O=Oin))
    out['best_violations'] = best
    return out


def a2_table(p):
    """for M' = (p-1)/2 aligned directions: the (e, d0) pairs (C = 4, k = 3) where A2* would contradict, using
    rhobar in [0, d0/2] (worst case d0/2)."""
    m = (p - 1) / 2
    rows = []
    for e in range(1, 3 * p + 1):
        bite = [d0 for d0 in range(0, int(0.3 * p) + 1) if pgp.a2star(p, e, 3, d0, d0 / 2) < m]
        if bite:
            rows.append((e, max(bite)))
    return rows


def main():
    primes = pgp.primes_between(29, 101)
    if len(sys.argv) > 1:
        primes = [int(x) for x in sys.argv[1:]]
    res = {}
    t0 = time.time()
    for p in primes:
        r = run(p)
        tab = a2_table(p)
        r['a2_bites_e_range'] = [tab[0][0], tab[-1][0]] if tab else None
        r['a2_bites_max_d0'] = max(d for _, d in tab) if tab else None
        r['blokhuis_e_min'] = (3 * (p + 1)) // 2 - 4 - p  # |A| >= 3(p+1)/2 - w, w <= 4 (nontrivial blocking set)
        res[p] = r
        print(p, round(time.time() - t0), 'clean:', len(r['clean_found']), 'best viol:', r['best_violations'][0],
              'A2* bites for e in', r['a2_bites_e_range'], 'd0 up to', r['a2_bites_max_d0'], flush=True)
    json.dump(res, open(os.path.join(OUT, 's3_split_torus.json'), 'w'))


if __name__ == '__main__':
    main()
