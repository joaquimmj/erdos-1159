"""Theorem 1 decomposition in characteristic 3 (G = F_q^2 = F_3^{2r}, q = 9, 27): two-graph {(x, +-x^3)} u {V_inf},
Baer PG(2,3) and Hermitian unital at q = 9; two-graph at q = 27; one greedy (0..C)-set of the same size each.
Uses the F_3^{2r} field / load / N3 code of wave 49 (imported read-only).
usage: nice -n 19 python3 run_char3_strata.py OUT.jsonl"""
import os, sys, json, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'notes/research/2026-12-13_wave49_prime_t1_normalised/scripts'))
from run_char3 import GF3r, norm, dual_load, all_loads, n3_split, greedy


def phis(F, h):
    q, r = F.q, F.r
    G = q * q
    f = h.astype(float) - h.mean()
    v = float((f ** 2).mean())
    X = np.fft.fftn(f.reshape((3,) * (2 * r)))
    A = np.real(np.fft.ifftn(np.abs(X) ** 2)); B = np.real(np.fft.ifftn(X * X))
    A0 = A.flat[0]
    PhiE = float(((A / A0) ** 4).sum()); PhiH = float(((B / A0) ** 4).sum()); N2 = float(((A / A0) ** 2).sum())
    Q8 = float((np.abs(X) ** 8).sum()) / (G ** 7 * v ** 4)
    return dict(PhiE=PhiE, PhiH=PhiH, N2=N2, ovl=6 * N2 ** 2 / G - 4 * Q8)


if __name__ == '__main__':
    out = open(sys.argv[1], 'a'); rng = np.random.default_rng(3252)
    for r in (2, 3):
        F = GF3r(r); q = F.q
        sets = {}
        tg = set()
        for x in range(q):
            y = F.pw(x, 3)
            tg.add((x, y, 1)); tg.add((x, int(F.neg[y]), 1))
        tg.add((0, 1, 0)); sets['twograph'] = sorted(tg)
        if r == 2:
            sets['baer'] = sorted(set(norm(F, v) for v in itertools.product(range(3), repeat=3) if any(v)))
            pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, y, 0) for y in range(q)] + [(0, 1, 0)]
            sets['unital'] = [P for P in pts if F.add[F.add[F.pw(P[0], 4), F.pw(P[1], 4)], F.pw(P[2], 4)] == 0]
        for name, S in list(sets.items()):
            L = all_loads(F, S); K = int(L.max())
            g = greedy(F, len(S), K, rng)
            for nm, T in ((name, S), ('greedy_for_' + name, g)):
                if T is None:
                    continue
                h = dual_load(F, T)
                res = n3_split(F, h); ph = phis(F, h)
                rec = dict(q=q, kind=nm, s=len(T), N3=res['N3'], **ph)
                rec['Rgen'] = rec['N3'] - 3 * ph['PhiE'] - ph['PhiH'] + ph['ovl']
                out.write(json.dumps(rec) + '\n'); out.flush(); print(json.dumps(rec), flush=True)
