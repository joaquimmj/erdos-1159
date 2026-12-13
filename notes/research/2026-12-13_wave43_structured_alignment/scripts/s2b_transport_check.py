"""s2b: direct check of Props S1/S2 (transport + invariant criterion) at small d0, independent of any point set.
For each group G of s1 at p in a list, each line l with a G_l-orbit of size <= 4 (contains V) and each G_l-orbit O
of directions with |O| >= 6, and d0 in {2, 4, 6, 8, 10} with d0 < |O| - 1: draw a random defect multiset at one
direction m0 that is invariant under the stabiliser of m0 in G_l (in particular under the scalar part), transport it
to every m in O by the elements of G_l (lines through R_m0 -> lines through R_gm0), and test whether O is aligned as
a whole (one Phi of total degree d0).  Prop S2 predicts: always aligned iff there is a G_l-invariant of degree s
non-vanishing at O, otherwise aligned with probability ~ 0.  Records the empirical rate.
Output: ../data/s2b_transport_check.json"""
import os, sys, json, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp
import groups_lsinv as gl
from s1_line_stabilisers import norm_index, conic_gens, specs_for
from s2_forced_alignment import whole_aligned

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def run(p, rng, draws=3):
    G = pgp.PG(p)
    res = []
    for sp in specs_for(p):
        name = sp.split(':')[0]
        if name.startswith('singer') or (name == 'kr' and sp not in ('kr:2', 'kr:3', 'kr:4')):
            continue
        gens = conic_gens(name, int(sp.split(':')[1]), p) if name in ('csd', 'cnd', 'k-1') else gl.gens_for(sp, p)
        el = pgp.closure(gens, p, limit=3000)
        if el is None:
            continue
        limg = np.array([norm_index(G.P @ np.array(pgp.adj3(M, p), dtype=np.int64), p) for M in el])
        pimgs = None
        seen = np.zeros(G.N, bool)
        for l in range(G.N):
            if seen[l]:
                continue
            seen[np.unique(limg[:, l])] = True
            stab = [el[t] for t in range(len(el)) if limg[t, l] == l]
            pts = G.line_points(G.pts[l])
            Pm = G.P[pts]
            im = np.array([norm_index((np.array(M, dtype=np.int64) @ Pm.T).T, p) for M in stab])
            rem = set(int(x) for x in pts); lorbs = []
            while rem:
                x = rem.pop(); j = int(np.nonzero(pts == x)[0][0]); o = set(int(y) for y in im[:, j])
                rem -= o; lorbs.append(sorted(o))
            small = [o for o in lorbs if len(o) <= 4]
            if not small or max(len(o) for o in lorbs) < 6:
                continue
            V = small[0][0]
            Minv = pgp.frame_inv(G, G.pts[l], V)
            Mfwd = np.array(pgp.adj3(Minv.tolist(), p), dtype=np.int64)  # proportional to Minv^{-1}
            Xl = (Minv @ G.P[pts].T % p).T
            m_of = {int(x): int(v * pow(int(u), p - 2, p) % p) for x, (u, v, z) in zip(pts, Xl) if u % p}
            for o in lorbs:
                if len(o) < 6 or any(x not in m_of for x in o):
                    continue
                m0pt = o[0]; m0 = m_of[m0pt]
                j0 = int(np.nonzero(pts == m0pt)[0][0])
                # stabiliser of m0 within G_l, and one element per image
                rep = {}
                st0 = []
                for t, M in enumerate(stab):
                    img = int(im[t, j0])
                    if img == m0pt:
                        st0.append(M)
                    rep.setdefault(img, M)
                for d0 in (2, 4, 6, 8, 10):
                    if d0 >= len(o) - 1:
                        continue
                    hits = 0
                    for _ in range(draws):
                        # random multiset at m0, closed under st0 (orbits of st0 on the pencil of R_m0)
                        def tr(M, m, cs):
                            out = []
                            for c in cs:
                                Lnew = np.array([m, p - 1, c], dtype=np.int64)
                                Lold = Lnew @ Minv % p
                                Lold2 = Lold @ np.array(pgp.adj3(M, p), dtype=np.int64) % p
                                Ln = Lold2 @ Mfwd % p
                                f = pow(int((-Ln[1]) % p), p - 2, p)
                                out.append((int(Ln[0] * f % p), int(Ln[2] * f % p)))
                            return out
                        roots = []
                        tries = 0
                        while len(roots) < d0 and tries < 50:
                            tries += 1
                            c = rng.randrange(p)
                            orbc = sorted(set(cc for (mm, cc) in tr_all(st0, m0, c, tr)))
                            if len(roots) + len(orbc) <= d0:
                                roots += orbc
                        if len(roots) != d0:
                            continue
                        items = []
                        for img, M in rep.items():
                            lst = tr(M, m0, roots)
                            m = lst[0][0]
                            items.append((m, pgp.poly_from_roots([cc for _, cc in lst], p)))
                        hits += whole_aligned(items, d0, p)
                    res.append(dict(spec=sp, l=l, orbit=len(o), d0=d0, draws=draws, aligned=hits))
    return res


def tr_all(st0, m0, c, tr):
    out = []
    for M in st0:
        out += tr(M, m0, [c])
    return out


def main():
    primes = [int(x) for x in sys.argv[1:]] or [29, 31, 37, 41, 43, 61, 71, 73, 101]
    rng = random.Random(7)
    allres = {}
    for p in primes:
        t0 = time.time()
        allres[p] = run(p, rng)
        agg = {}
        for r in allres[p]:
            a = agg.setdefault(r['spec'], [0, 0, 0])
            a[2] = max(a[2], r['orbit'])
            if r['aligned'] == r['draws']:
                a[0] = max(a[0], r['orbit'])
            if r['aligned'] > 0:
                a[1] = max(a[1], r['orbit'])
        print(p, round(time.time() - t0, 1), 'spec: [max orbit always aligned, max orbit ever aligned, max orbit]',
              sorted(agg.items(), key=lambda kv: -kv[1][1])[:6], flush=True)
    json.dump(allres, open(os.path.join(OUT, 's2b_transport_check.json'), 'w'))


if __name__ == '__main__':
    main()
