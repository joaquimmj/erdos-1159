"""Theorem A / Lemma F / Blokhuis floors against all prime witnesses of the W50 census manifest.
Checker A' (hcount) on every point; checker B (projection) on every point for p <= PB, else on a
sample of 600 points plus every point where a minimum is attained.
usage: python3 analyse_primes.py MANIFEST OUT.tsv PMAX PB"""
import sys, json, math, time
import numpy as np
from hpl import Plane, profile_B, read_points, to_indices
from hcount import h_counts

ROOT = '../../../../'
man = json.load(open(sys.argv[1]))
out = open(sys.argv[2], 'w')
PMAX = int(sys.argv[3]); PB = int(sys.argv[4])
planes = {}
cols = ['p', 'C', 's', 'ess', 'BB_min_slack', 'A3_floor', 'h3_ess_min', 'A4_floor', 'h4_ess_min',
        'nonU3_at_argmin', 'h4_nonEss_in_min', 'h4_out_min', 'F4_out_floor', 'h3_out_min', 'h2_out_min',
        'Bl_h2_floor', 'B_agree', 'B_mode', 'path']
out.write('\t'.join(cols) + '\n')
rng = np.random.default_rng(7)
for rec in sorted(man, key=lambda r: (r['p'], r['C'], r['s'])):
    p, C = rec['p'], rec['C']
    if p > PMAX:
        continue
    if p not in planes:
        planes[p] = Plane(p)
    PL = planes[p]; q = p
    S = to_indices(PL, read_points(ROOT + rec['path']))
    s = len(S)
    ld, cnt = h_counts(PL, S, C)
    assert ld.min() >= 1 and ld.max() == C and s == rec['s'], (rec, ld.min(), ld.max(), s)
    inS = np.zeros(PL.N, bool); inS[S] = True
    tang = (q + 1) - cnt[2]                 # lines of load exactly 1 through V
    ess = inS & (tang >= 1)
    bb = tang[ess] - (2 * q + 1 - s)       # Blokhuis-Brouwer slack (must be >= 0)
    A3 = math.ceil(max(q - 1, s - q - 2) / (C - 2))
    A4 = math.ceil(max(2 * q - s - 1, s - 2 * q - 3, 0) / (C - 3))
    h3e = cnt[3][ess]; h4e = cnt[4][ess]
    v = np.where(ess)[0][np.argmin(h4e)]
    out_ = ~inS
    F4 = max(0, math.ceil((s - 3 * (q + 1)) / (C - 3)))
    Bl = math.ceil((s - q - 1) / (C - 1))
    # checker B
    if p <= PB:
        pts = np.arange(PL.N); mode = 'all'
    else:
        pts = np.unique(np.concatenate([rng.choice(PL.N, 600, replace=False),
                                        [v, np.where(out_)[0][np.argmin(cnt[4][out_])],
                                         np.where(out_)[0][np.argmin(cnt[2][out_])]]])); mode = 'sample'
    ok = True
    P = PL.pts[S]
    F = PL.F
    for w in pts:
        V = PL.pts[w]
        others = P[~(P == V).all(1)]
        L = PL.cross(np.broadcast_to(V, others.shape), others)
        piv = np.where(L[:, 2] != 0, L[:, 2], np.where(L[:, 1] != 0, L[:, 1], L[:, 0]))
        W = F.mul[L, F.inv[piv][:, None]]
        _, c = np.unique(W[:, 0] * q * q + W[:, 1] * q + W[:, 2], return_counts=True)
        c = c + int(inS[w])
        nlines_hit = len(c)
        if not inS[w] and nlines_hit != q + 1:
            ok = False                      # blocking violated
        for t in range(2, C + 1):
            if (c >= t).sum() != cnt[t][w]:
                ok = False
        if c.max() > C:
            ok = False
    # non-U3 lines at argmin (lines through v with load != 3)
    Vv = PL.pts[v]; others = P[~(P == Vv).all(1)]
    L = PL.cross(np.broadcast_to(Vv, others.shape), others)
    piv = np.where(L[:, 2] != 0, L[:, 2], np.where(L[:, 1] != 0, L[:, 1], L[:, 0]))
    W = F.mul[L, F.inv[piv][:, None]]
    _, c = np.unique(W[:, 0] * q * q + W[:, 1] * q + W[:, 2], return_counts=True)
    nonU3 = (q + 1) - int((c + 1 == 3).sum())
    nonEss = inS & ~ess
    row = [p, C, s, int(ess.sum()), int(bb.min()), A3, int(h3e.min()), A4, int(h4e.min()), nonU3,
           int(cnt[4][nonEss].min()) if nonEss.any() else -1, int(cnt[4][out_].min()), F4,
           int(cnt[3][out_].min()), int(cnt[2][out_].min()), Bl, ok, mode, rec['path']]
    out.write('\t'.join(map(str, row)) + '\n'); out.flush()
