"""Theorem B check at EVERY essential point V in S: u(V) = #lines through V of load != 3 satisfies
u(V) <= 2 + (C-2) h_4(V); also Theorem A at every essential point (not only at the minimum), and the
band statement s in [2q-1-(C-3)h, 2q+3+(C-3)h] for h = h_4(V).
Checker A' counts; the per-point profile is recomputed by projection (checker B) at every point with
h_4(V) <= 3 and at 200 random essential points.
usage: python3 check_thmB.py MANIFEST PMAX  (prime witnesses) ; YES sets via yes_thmB()"""
import sys, json, math
import numpy as np
from hpl import Plane, read_points, to_indices
from hcount import h_counts

ROOT = '../../../../'
rng = np.random.default_rng(3)


def profile_at(PL, S, w):
    F, q = PL.F, PL.q
    P = PL.pts[S]
    V = PL.pts[w]
    others = P[~(P == V).all(1)]
    L = PL.cross(np.broadcast_to(V, others.shape), others)
    piv = np.where(L[:, 2] != 0, L[:, 2], np.where(L[:, 1] != 0, L[:, 1], L[:, 0]))
    W = F.mul[L, F.inv[piv][:, None]]
    _, c = np.unique(W[:, 0] * q * q + W[:, 1] * q + W[:, 2], return_counts=True)
    inS = (P == V).all(1).any()
    c = c + int(inS)
    full = np.concatenate([c, np.full(q + 1 - len(c), int(inS))])
    return full


def check(PL, S, label):
    q = PL.q; s = len(S)
    ld, cnt = h_counts(PL, S, 9)
    C = int(ld.max())
    inS = np.zeros(PL.N, bool); inS[S] = True
    tang = (q + 1) - cnt[2]
    ess = np.where(inS & (tang >= 1))[0]
    h4 = cnt[4][ess]; h3 = cnt[3][ess]
    u = (q + 1) - (cnt[3][ess] - cnt[4][ess])
    okB_thm = bool((u <= 2 + (C - 2) * h4).all())
    A3 = np.ceil(max(q - 1, s - q - 1) / (C - 2)); A4 = np.ceil(max(2 * q - s - 1, s - 2 * q - 1, 0) / (C - 3))
    okA = bool((h3 >= A3).all() and (h4 >= A4).all())
    band = bool(((2 * q - 1 - (C - 3) * h4 <= s) & (s <= 2 * q + 1 + (C - 3) * h4)).all())
    # Theorem B sharp form: u <= 2 + (C-2)h if s <= 2q+1, u <= 2q+2-s+(C-2)h otherwise
    okB_thm = okB_thm and bool((u <= np.where(s <= 2 * q + 1, 2, 2 * q + 2 - s) + (C - 2) * h4).all())
    sample = np.unique(np.concatenate([ess[h4 <= 3], rng.choice(ess, min(200, len(ess)), replace=False)]))
    okproj = True
    for w in sample:
        f = profile_at(PL, S, w)
        i = int(np.where(ess == w)[0][0])
        if (f >= 4).sum() != h4[i] or (f != 3).sum() != u[i] or (f == 1).sum() != tang[w]:
            okproj = False
    slack = (2 + (C - 2) * h4 - u)
    return dict(label=label, q=q, C=C, s=s, ess=len(ess), thmB=okB_thm, thmA=okA, band=band, proj=okproj,
                min_slackB=int(slack.min()), n_h4le3=int((h4 <= 3).sum()), min_u=int(u.min()))


if __name__ == '__main__':
    man = json.load(open(sys.argv[1])); PMAX = int(sys.argv[2])
    planes = {}
    bad = 0; n = 0; tot_le3 = 0
    for rec in sorted(man, key=lambda r: (r['p'], r['C'], r['s'])):
        p = rec['p']
        if p > PMAX:
            continue
        PL = planes.setdefault(p, Plane(p))
        r = check(PL, to_indices(PL, read_points(ROOT + rec['path'])), rec['path'])
        n += 1; tot_le3 += r['n_h4le3']
        if not (r['thmB'] and r['thmA'] and r['band'] and r['proj']):
            bad += 1; print('FAIL', r)
        if r['n_h4le3'] or r['min_slackB'] == 0:
            print(r)
    print('sets', n, 'failures', bad, 'essential points with h4<=3:', tot_le3)
