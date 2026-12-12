"""Exact overlap moments over G = PGL(3,q) (Lemma 3 of the memo) vs Monte Carlo.
E_g[(|gS∩S|)_k] = sum over G-orbits O on ordered k-tuples of distinct points of n_O(S)^2/|O|.
k = 4 orbits: frames (|O| = |G|); exactly-3-collinear (4 orbits, each N(N-1)(q-1)q^2);
4 collinear with cross-ratio lam (|O| = N(q+1)q(q-1) each).  Also k = 1, 2, 3.
usage: python3 moments.py q C samples file ..."""
import sys, json, itertools
import numpy as np
import gf, analyze

def exact(P, S):
    q, N = P.q, P.N; n = len(S)
    G = q**3 * (q**3 - 1) * (q**2 - 1)
    x = P.loads(S).astype(object)
    Tc = sum(int(k) * (int(k) - 1) * (int(k) - 2) for k in x)       # ordered collinear triples
    Tn = n * (n - 1) * (n - 2) - Tc
    m1 = n * n / N
    m2 = (n * (n - 1)) ** 2 / (N * (N - 1))
    m3 = Tc ** 2 / (N * (N - 1) * (q - 1)) + Tn ** 2 / (N * (N - 1) * q * q)
    # k = 4: collinear 4-tuples by cross ratio (computed via analyze.cross_ratios-like loop)
    inS = np.zeros(P.N + 1, bool); inS[S] = True
    ad, mu, ng, inv = P.F['ad'], P.F['mu'], P.F['neg'], P.F['inv']
    sub = lambda a, b: ad[a, ng[b]]
    cr = {}
    E3 = 0   # ordered 4-tuples with exactly 3 collinear, for one position pattern (4th point last)
    loads = P.loads(S)
    for L in range(P.N):
        k = int(loads[L])
        if k >= 3: E3 += k * (k - 1) * (k - 2) * (n - k)
        if k < 4: continue
        pl = P.pts_of_line[L]; out = [y for y in pl if not inS[y]]
        u, v = P.pts[out[0]], P.pts[out[1]]
        ts = []
        for y in pl:
            if not inS[y]: continue
            X = P.pts[y]
            for (i, j) in ((0, 1), (0, 2), (1, 2)):
                D = sub(mu[u[i], v[j]], mu[u[j], v[i]])
                if D: break
            al = mu[sub(mu[X[i], v[j]], mu[X[j], v[i]]), inv[D]]
            be = mu[sub(mu[u[i], X[j]], mu[u[j], X[i]]), inv[D]]
            ts.append(int(mu[al, inv[be]]))
        for t1, t2, t3, t4 in itertools.permutations(ts, 4):
            lam = int(mu[mu[sub(t1, t3), sub(t2, t4)], inv[mu[sub(t1, t4), sub(t2, t3)]]])
            cr[lam] = cr.get(lam, 0) + 1
    T4c = sum(cr.values())
    frames = n * (n - 1) * (n - 2) * (n - 3) - T4c - 4 * E3
    m4 = frames ** 2 / G + 4 * E3 ** 2 / (N * (N - 1) * (q - 1) * q * q) + sum(c * c for c in cr.values()) / (N * (q + 1) * q * (q - 1))
    return dict(m1=m1, m2=m2, m3=m3, m4=m4, m4_frames_part=frames ** 2 / G, G=G)

if __name__ == '__main__':
    q, C, m = map(int, sys.argv[1:4]); P = gf.Plane(q)
    rng = np.random.default_rng(99)
    for f in sys.argv[4:]:
        S = gf.read_set(f, P)
        ex = exact(P, S)
        inS = np.zeros(P.N + 1, bool); inS[S] = True
        Ms = rng.integers(0, q, size=(m, 3, 3))
        D = analyze.det3(P, Ms[:, :, 0], Ms[:, :, 1], Ms[:, :, 2]); Ms = Ms[D != 0]
        ov = np.concatenate([analyze.overlap_many(P, Ms[s:s + 50000], P.pts[S], inS) for s in range(0, len(Ms), 50000)]).astype(float)
        mc = dict(mc1=ov.mean(), mc2=(ov * (ov - 1)).mean(), mc3=(ov * (ov - 1) * (ov - 2)).mean(),
                  mc4=(ov * (ov - 1) * (ov - 2) * (ov - 3)).mean(), samples=len(ov))
        ex.update(mc); ex.update(label=f.split('/')[-1], q=q, size=len(S))
        # Markov bound on the delta-approximate stabiliser X_delta = {g: |gS∩S| >= delta|S|}, delta = 1/2
        d = len(S) / 2
        ex['Xhalf_density_bound'] = ex['m4'] / (d * (d - 1) * (d - 2) * (d - 3))
        ex['Xhalf_size_bound'] = ex['Xhalf_density_bound'] * ex['G']
        print(json.dumps(ex), flush=True)
