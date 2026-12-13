"""s1: symmetry ceiling for alignment.  For each structured group G <= PGL(3,p) (the lsinv / sweep groups, the conic
stabilisers csd:m (dihedral, m | p-1) and cnd:m (dihedral, m | p+1) acting on the conic xz = y^2, and the split
conic torus 'k-1' = csd:(p-1) without the swap), and each line l, compute the stabiliser G_l and its orbits on the
p+1 points of l.  Report
  sigma   = max over l of the largest G_l-orbit on l,
  sigma_C = the same, over lines l on which G_l has an orbit of size <= C (needed: S cap l is a non-empty union
            of G_l-orbits with at most C points), for C = 4, 5, 7.
By the transport lemma (memo, Prop S1), a G-orbit of directions is aligned as a block or not at all, so sigma_C is
the largest number of directions that symmetry alone can make aligned on one line.  Compare with A2*'s need
5p/9 + O(d0) at the C = 4 centre and Prop U's |A|/C.
Output: ../data/s1_line_stabilisers.json"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp
import groups_lsinv as gl

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def norm_index(V, p):
    """V: (n,3) int array of nonzero vectors -> point indices in pgp.PG order."""
    V = V % p
    out = np.empty(len(V), dtype=np.int64)
    z = V[:, 2] != 0
    zi = np.array([pow(int(t), p - 2, p) for t in V[z, 2]], dtype=np.int64)
    out[z] = (V[z, 0] * zi % p) * p + V[z, 1] * zi % p
    y = (~z) & (V[:, 1] != 0)
    yi = np.array([pow(int(t), p - 2, p) for t in V[y, 1]], dtype=np.int64)
    out[y] = p * p + V[y, 0] * yi % p
    out[(~z) & (~y)] = p * p + p
    return out


def sym2(a, b, c, d, p):
    return [[a * a % p, 2 * a * b % p, b * b % p], [a * c % p, (a * d + b * c) % p, b * d % p],
            [c * c % p, 2 * c * d % p, d * d % p]]


def conic_gens(kind, m, p):
    g = gl.prim_root(p)
    if kind in ('csd', 'cs', 'k-1'):
        z = pow(g, (p - 1) // m, p)
        gens = [sym2(z, 0, 0, 1, p)]
        if kind == 'csd':
            gens.append(sym2(0, 1, 1, 0, p))
        return gens
    # non-split: F_{p^2} = F_p(sqrt(delta)), a + b sqrt(delta) <-> [[a, b delta], [b, a]]
    delta = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)
    # find a generator of F_{p^2}^* (as (a,b)) by brute force on the order of its image mod F_p^*
    def mul(u, v):
        return ((u[0] * v[0] + u[1] * v[1] * delta) % p, (u[0] * v[1] + u[1] * v[0]) % p)
    def pw(u, e):
        r = (1, 0)
        while e:
            if e & 1: r = mul(r, u)
            u = mul(u, u); e >>= 1
        return r
    for a in range(p):
        for b in range(1, p):
            u = pw((a, b), p - 1)           # x -> x^(p-1) maps F_{p^2}^*/F_p^* isomorphically onto the norm-1 group
            ok = all(pw(u, (p + 1) // q) != (1, 0) for q in gl.prime_factors(p + 1))
            if ok:
                w = pw((a, b), (p + 1) // m)
                gens = [sym2(w[0], w[1] * delta % p, w[1], w[0], p)]
                if kind == 'cnd':
                    gens.append(sym2(1, 0, 0, p - 1, p))
                return gens
    raise RuntimeError


def analyse_group(G, elems, Cs=(4, 5, 7)):
    p = G.p
    Lm = G.P  # lines indexed like points (dual triples)
    imgs = []
    for M in elems:
        A = np.array(pgp.adj3(M, p), dtype=np.int64)
        imgs.append(norm_index(Lm @ A, p))
    imgs = np.array(imgs)  # (|G|, N): image of each line
    seen = np.zeros(G.N, bool)
    sigma = 0; sigmaC = {C: 0 for C in Cs}; best_line = None
    for l in range(G.N):
        if seen[l]:
            continue
        orb = np.unique(imgs[:, l]); seen[orb] = True
        stab = [t for t in range(len(elems)) if imgs[t, l] == l]
        pts = G.line_points(G.pts[l])
        Pm = G.P[pts]
        pim = np.array([norm_index((np.array(elems[t], dtype=np.int64) @ Pm.T).T, p) for t in stab])
        # orbits on l
        rem = set(int(x) for x in pts); sizes = []
        while rem:
            x = rem.pop()
            j = int(np.nonzero(pts == x)[0][0])
            o = set(int(y) for y in pim[:, j]); rem -= o; sizes.append(len(o))
        mx = max(sizes); mn = min(sizes)
        if mx > sigma:
            sigma = mx; best_line = dict(l=l, stab=len(stab), orbit_sizes=sorted(sizes, reverse=True)[:6])
        for C in Cs:
            if mn <= C:
                sigmaC[C] = max(sigmaC[C], mx)
    return dict(order=len(elems), sigma=sigma, sigmaC=sigmaC, best_line=best_line)


def specs_for(p):
    sp = ['tetra', 'octa']
    if p % 5 in (1, 4): sp.append('icosa')
    if p % 3 == 1: sp += ['hesse', 'hesse_sub', 'torus:3', 'toruscyc:3']
    if p % 7 == 1: sp.append('klein')
    N = p * p + p + 1
    ds = [d for d in gl.divisors(N) if 1 < d <= 400]
    sp += [f'singer:{d}:1' for d in ds[:3]]
    sp += [f'kr:{r}' for r in gl.kr_classes(p, 4)]
    for m in gl.divisors(p - 1):
        if m >= 3: sp.append(f'csd:{m}')
    for m in gl.divisors(p + 1):
        if m >= 3: sp.append(f'cnd:{m}')
    sp.append(f'k-1:{p - 1}')
    return sp


def main():
    primes = pgp.primes_between(29, 101)
    if len(sys.argv) > 1:
        primes = [int(x) for x in sys.argv[1:]]
    res = {}
    t0 = time.time()
    for p in primes:
        G = pgp.PG(p)
        res[p] = {}
        for sp in specs_for(p):
            name = sp.split(':')[0]
            if name in ('csd', 'cnd', 'k-1'):
                gens = conic_gens(name, int(sp.split(':')[1]), p)
            else:
                gens = gl.gens_for(sp, p)
            el = pgp.closure(gens, p, limit=3000)
            if el is None:
                continue
            r = analyse_group(G, el)
            res[p][sp] = r
        top = sorted(res[p].items(), key=lambda kv: -kv[1]['sigmaC'][4])[:4]
        print(p, round(time.time() - t0), '5p/9=%.1f' % (5 * p / 9),
              [(k, v['order'], v['sigma'], v['sigmaC'][4]) for k, v in top], flush=True)
    json.dump(res, open(os.path.join(OUT, 's1_line_stabilisers.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
