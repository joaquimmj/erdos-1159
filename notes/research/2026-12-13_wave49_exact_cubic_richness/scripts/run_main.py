"""Main scan: invariant-family (exact / high-sensitivity) and general cubic (and quartic) richness
on the stored K7/K8 witnesses p = 59..193, with controls:
  RG = random union of Stab-orbits with the witness's orbit-size profile (same group, orbit mode),
  U  = uniform random set of the same size (same curve family as the witness, per-point mode),
  K  = random greedy (0..C)-set of the same size (p < 150; same family, per-point mode).
Usage: python3 run_main.py PART NPARTS OUTFILE [deg4]"""
import sys, json, time, os
import numpy as np
from curves import *
import witnesses as W

build()


def g_orbits_all(G, p):
    P = all_points(p); n = len(P)
    lab = -np.ones(n, dtype=np.int64)
    imgs = [index_of(P @ M.T % p, p) for M in G]
    # union-find over generators = all elements (G small)
    parent = np.arange(n)
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for im in imgs:
        for a in range(n):
            ra, rb = find(a), find(int(im[a]))
            if ra != rb: parent[ra] = rb
    roots = np.array([find(a) for a in range(n)])
    return roots


def rg_control(S, G, p, rng):
    roots = g_orbits_all(G, p)
    P = all_points(p)
    sidx = index_of(S, p)
    orbsz = np.bincount(roots, minlength=len(P))
    prof = {}
    for r in np.unique(roots[sidx]):
        prof.setdefault(int(orbsz[r]), 0); prof[int(orbsz[r])] += 1
    chosen = []
    for sz, k in prof.items():
        cands = np.array([r for r in np.unique(roots) if orbsz[r] == sz])
        pick = rng.choice(cands, size=min(k, len(cands)), replace=False)
        for r in pick: chosen += np.nonzero(roots == r)[0].tolist()
    return P[np.array(chosen)]


def capped_random(p, s, C, rng):
    P = all_points(p); load = np.zeros(len(P), dtype=np.int64); ch = []
    for i in rng.permutation(len(P)):
        on = (P @ P[i]) % p == 0
        if load[on].max() < C:
            load[on] += 1; ch.append(i)
            if len(ch) == s: return P[np.array(ch)]
    return None


def one(p, S, G, kind, deg, plane, seed, gen_budget, use_orbits, out, tag, C, exact_only=False):
    t0 = time.time()
    r = scan_family(p, S, deg, G, plane, seed=seed, use_orbits=use_orbits, gen_budget=gen_budget, exact_only=exact_only)
    L = loads(S, p, plane.P)
    rec = dict(tag=tag, p=p, C=C, kind=kind, deg=deg, s=len(S), exact_only=exact_only, minload=int(L.min()), maxload=int(L.max()),
               G=len(G), inv=summarize_inv(r['inv']), inv_all=[{k: v for k, v in x.items() if k != 'coef'} for x in r['inv']],
               inv_best_coef=(max(r['inv'], key=lambda x: x['m'])['coef'] if r['inv'] else None),
               gen=r['gen'], skipped=r.get('skipped'), secs=round(time.time() - t0, 1))
    out.write(json.dumps(rec) + '\n'); out.flush()
    g = r['gen'] or {}
    print('%-26s %-3s d=%d s=%d |G|=%d inv=%s (exact %s, rand k95pts<=%s) gen=%s[k95 %s] %.0fs' % (
        tag, kind, deg, len(S), len(G), rec['inv'].get('best'), rec['inv'].get('exact_best'),
        rec['inv'].get('rand_k95_max'), g.get('m'), g.get('k95'), rec['secs']), flush=True)


def main():
    part, nparts, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    deg4 = len(sys.argv) > 4
    jobs = W.MAIN + W.UNSTR
    done = set()
    if os.path.exists(outf):
        for ln in open(outf):
            r = json.loads(ln)
            if r['kind'] == 'U' or (r['kind'] == 'W' and r['G'] == 1): done.add(r['tag'])
    with open(outf, 'a') as out:
        for ji, (p, rel, C, src) in enumerate(jobs):
            if ji % nparts != part: continue
            S = read_set(W.path(rel), p); tag = rel.split('/')[-1].replace('.txt', '') + ('' if src != 'G36' else '_w49')
            if tag in done: continue
            G, _ = stabiliser(S, p)
            plane = Plane(p)
            rng = np.random.default_rng(1000 + p + ji)
            degs = (3, 4) if deg4 else (3,)
            for deg in degs:
                gb = 5e8 if deg == 3 else None
                one(p, S, G, 'W', deg, plane, 1, gb, True, out, tag, C)
                if len(G) > 1:
                    for k in range(2 if deg == 3 else 1):
                        R = rg_control(S, G, p, rng)
                        one(p, R, G, 'RG', deg, plane, 2 + k, gb, True, out, tag, C)
                    if deg == 3:
                        U = all_points(p)[rng.choice(p * p + p + 1, len(S), replace=False)]
                        one(p, U, G, 'U', deg, plane, 5, gb, False, out, tag, C, exact_only=True)
                        if p < 150:
                            K = capped_random(p, len(S), C, rng)
                            if K is not None:
                                one(p, K, G, 'K', deg, plane, 6, gb, False, out, tag, C, exact_only=True)


if __name__ == '__main__':
    main()
