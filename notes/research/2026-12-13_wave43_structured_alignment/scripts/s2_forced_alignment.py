"""s2: which symmetric configurations are aligned *automatically*?  For each group G (as in s1) at p = 29..101 and
each line l whose stabiliser G_l has an orbit of size <= 4 (the point V) and a direction orbit of size >= 6, draw
random G_l-invariant sets S = (union of random G-orbits of points, minus l) + (the G_l-orbit of V), |S| ~ 2p, and
test whether each G_l-orbit O of directions (R_m notin S) is aligned as a whole: for every level i the points
(m, c_i(E_m)), m in O, lie on one polynomial of degree <= i (formal defects eps = (n-1) mod 3, C = 4;
cleanliness is irrelevant for the algebra).  Prop S1 says alignment of O is all-or-nothing up to the uniqueness
condition |O| > d; Prop S2 predicts automatic alignment exactly when the invariant ring of the linear part of
G_l has an invariant of degree s = |scalar part| that is non-zero at the directions of O.
Output: ../data/s2_forced_alignment.json"""
import os, sys, json, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp
import groups_lsinv as gl
from s1_line_stabilisers import norm_index, conic_gens, specs_for

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def whole_aligned(items, d, p):
    """items: list of (m, coef) with common degree d; True iff all levels fit degree <= i on the whole set."""
    ms = [m for m, _ in items]
    n = len(ms)
    for i in range(1, d + 1):
        if n <= i + 1:
            continue
        xs = ms[:i + 1]
        L = pgp.lagrange_vals(xs, ms, p)
        val = np.zeros(n, dtype=np.int64)
        for t in range(i + 1):
            val = (val + L[t] * items[t][1][i]) % p
        if any(val[j] != items[j][1][i] % p for j in range(n)):
            return False
    return True


def run_group(G, sp, elems, rng, trials=4, C=4):
    p = G.p; k = C - 1
    E = [np.array(M, dtype=np.int64) for M in elems]
    pimg = np.array([norm_index((M @ G.P.T).T, p) for M in E])            # (|G|, N) point images
    limg = np.array([norm_index(G.P @ np.array(pgp.adj3(M, p), dtype=np.int64), p) for M in elems])
    # point orbits
    porb = -np.ones(G.N, dtype=np.int64); orbs = []
    for x in range(G.N):
        if porb[x] < 0:
            o = np.unique(pimg[:, x]); porb[o] = len(orbs); orbs.append(o)
    out = []
    seenl = np.zeros(G.N, bool)
    for l in range(G.N):
        if seenl[l]:
            continue
        seenl[np.unique(limg[:, l])] = True
        stab = [t for t in range(len(elems)) if limg[t, l] == l]
        pts = G.line_points(G.pts[l]); ptset = set(int(x) for x in pts)
        # G_l-orbits on l
        rem = set(ptset); lorbs = []
        while rem:
            x = rem.pop(); o = set(int(pimg[t, x]) for t in stab); rem -= o; lorbs.append(sorted(o))
        small = [o for o in lorbs if len(o) <= 4]
        big = max(len(o) for o in lorbs)
        if not small or big < 6:
            continue
        Vorb = min(small, key=len); V = Vorb[0]
        rec = dict(spec=sp, l=l, stab=len(stab), lorbit_sizes=sorted((len(o) for o in lorbs), reverse=True)[:5],
                   trials=[])
        for t in range(trials):
            order = list(range(len(orbs))); rng.shuffle(order)
            S = set(Vorb)
            for j in order:
                if len(S) >= 2 * p + 2:
                    break
                S |= set(int(x) for x in orbs[j] if int(x) not in ptset)
            D = pgp.pencil_data(G, sorted(S), G.pts[l], V, C)
            # direction orbits: R_m = R0 + m V in the frame; map m -> point index via frame
            Minv = pgp.frame_inv(G, G.pts[l], V)
            # recover points R_m directly: R_m are the points of l other than V, matched by frame coordinates
            Xl = (Minv @ G.P[pts].T % p).T
            m_of = {}
            for x, (u, v, z) in zip(pts, Xl):
                if u % p:
                    m_of[int(x)] = int(v * pow(int(u), p - 2, p) % p)
            res = []
            for o in lorbs:
                ms = [m_of[x] for x in o if x in m_of and m_of[x] in D['n']]
                if len(ms) < 6:
                    continue
                items = []
                for m in ms:
                    roots = pgp.defect(D['n'][m], k, p)
                    items.append((m, pgp.poly_from_roots(roots, p), len(roots), bool(D['clean'][m])))
                ds = sorted(set(it[2] for it in items))
                d = ds[0]
                al = whole_aligned([(m, c) for m, c, _, _ in items], d, p) if len(ds) == 1 else False
                res.append(dict(size=len(ms), d=ds, aligned=al, nclean=sum(it[3] for it in items)))
            rec['trials'].append(dict(e=D['e'], orbits=res))
        out.append(rec)
    return out


def main():
    primes = pgp.primes_between(29, 101)
    if len(sys.argv) > 1:
        primes = [int(x) for x in sys.argv[1:]]
    rng = random.Random(43)
    allres = {}
    t0 = time.time()
    for p in primes:
        G = pgp.PG(p)
        allres[p] = []
        for sp in specs_for(p):
            name = sp.split(':')[0]
            if name.startswith('singer'):
                continue  # line stabilisers of order <= 3 (s1)
            gens = conic_gens(name, int(sp.split(':')[1]), p) if name in ('csd', 'cnd', 'k-1') else gl.gens_for(sp, p)
            el = pgp.closure(gens, p, limit=3000)
            if el is None:
                continue
            allres[p] += run_group(G, sp, el, rng)
        # summary: largest aligned orbit with d >= 1, per spec
        summ = {}
        for r in allres[p]:
            for tr in r['trials']:
                for o in tr['orbits']:
                    key = r['spec']
                    s = summ.setdefault(key, [0, 0, 0])
                    s[2] = max(s[2], o['size'])
                    if o['aligned'] and o['d'][0] >= 1:
                        s[0] = max(s[0], o['size'])
                    if o['aligned'] and o['d'][0] >= 3:
                        s[1] = max(s[1], o['size'])
        top = sorted(summ.items(), key=lambda kv: -kv[1][0])[:5]
        print(p, round(time.time() - t0), 'max aligned orbit (d>=1, d>=3, max orbit):', top, flush=True)
    json.dump(allres, open(os.path.join(OUT, 's2_forced_alignment.json'), 'w'))


if __name__ == '__main__':
    main()
