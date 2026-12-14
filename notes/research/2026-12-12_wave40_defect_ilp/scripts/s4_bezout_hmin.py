"""Universal (Bezout) form of the Lemma-T family, measured on the sets.

For a line l and the set M of clean directions (R_m notin S, loads in [1,C] on the pencil), let Z be the set of
dual points (c, m), m in M, with n_m(c) >= 2 (the secants).  Any polynomial H(X,Y) of total degree h vanishing on Z
with H(X,m) != 0 for m in M gives (Prop U of the memo): every non-centre Q in A lies on <= h secants with slope in
M, there are z <= h centres, so  sum_m a_m <= h(|A| - z) + z|M|,  a_m = |A| - tau_m = #A-points on secants of
slope m.  The argument yields a contradiction iff this fails for the actual z; for all z in [0,h] iff
sum_m a_m > h(|A| - h) + h|M|  (the right side is increasing in z when |A| > |M|... checked numerically below).
h_need := largest h for which sum_m a_m > max_{0<=z<=h} [h(|A|-z) + z|M|].
h_min  := least h such that some nonzero H of total degree <= h vanishes on Z (rank of the evaluation matrix).
Since the sets exist, h_min > h_need must hold on every set (a consistency check, in every characteristic).
Also: greedy subset M' (directions added in order of fewest secants while a degree-h curve still exists) for each
h, to see whether some subset gets closer.  Writes ../data/s4_bezout_hmin.json."""
import os, sys, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import common

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def rank(Fd, M):
    M = M.copy(); r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0:
            continue
        pr = r + piv[0]
        if pr != r:
            M[[r, pr]] = M[[pr, r]]
        M[r] = Fd.mul[Fd.inv[M[r, c]], M[r]]
        nz = np.nonzero(M[:, c])[0]
        nz = nz[nz != r]
        if len(nz):
            M[nz] = Fd.sub[M[nz], Fd.mul[M[nz, c][:, None], M[r][None, :]]]
        r += 1
        if r == rows:
            break
    return r


def evalmat(Fd, pts, h):
    mons = [(a, b) for a in range(h + 1) for b in range(h + 1 - a)]
    M = np.array([[Fd.mul[Fd.pw[c, a], Fd.pw[m, b]] for a, b in mons] for c, m in pts], dtype=np.int64)
    return M, len(mons)


def has_curve(Fd, pts, h):
    if not pts:
        return True
    M, nm = evalmat(Fd, pts, h)
    return rank(Fd, M) < nm


def hmin(Fd, pts, hmax, hlo=0):
    for h in range(hlo, hmax + 1):
        if (h + 1) * (h + 2) // 2 > len(pts):
            return h
        if has_curve(Fd, pts, h):
            return h
    return None


def h_need(Asz, M, asum):
    best = -1
    for h in range(0, Asz + 1):
        worst = max(h * (Asz - z) + z * M for z in range(0, h + 1))
        if asum > worst:
            best = h
    return best


def analyse(q, S, C, max_lines=None, seed=3):
    G = common.plane(q)
    lines = list(range(G.N))
    if max_lines and len(lines) > max_lines:
        lines = random.Random(seed).sample(lines, max_lines)
    rows = []
    for l in lines:
        Sl = [x for x in S if G.I[l, x]]
        if not Sl:
            continue
        D = common.pencil_data(q, S, l, Sl[0], C); Fd = D['Fd']
        M = [m for m in D['dirs'] if D['clean'][m]]
        if len(M) < 2:
            continue
        Asz = len(D['A'])
        sec = {m: [c for c in range(q) if D['n'][m][c] >= 2] for m in M}
        a = {m: int(sum(D['n'][m][c] for c in sec[m])) for m in M}
        pts = [(c, m) for m in M for c in sec[m]]
        hn = h_need(Asz, len(M), sum(a.values()))
        hm = hmin(Fd, pts, 2 * q, max(len(v) for v in sec.values()))
        # greedy subsets
        order = sorted(M, key=lambda m: len(sec[m]))
        greedy = []
        for h in (range(1, q) if q <= 13 else ()):
            sub = []
            for m in order:
                trial = sub + [m]
                if has_curve(Fd, [(c, mm) for mm in trial for c in sec[mm]], h):
                    sub = trial
            if len(sub) >= 2:
                hn_s = h_need(Asz, len(sub), sum(a[m] for m in sub))
                greedy.append((h, len(sub), hn_s))
        best_g = min((h - hn_s for h, _, hn_s in greedy), default=None)
        rows.append(dict(l=l, w=D['w'], A=Asz, nM=len(M), nZ=len(pts), h_min=hm, h_need=hn,
                         greedy_min_gap=best_g, max_secants=max(len(v) for v in sec.values())))
    return rows


if __name__ == '__main__':
    W = common.witnesses()
    for f in sorted(os.listdir(OUT)):
        if f.startswith('nearmiss_p') and f.endswith('.txt'):
            q = int(f.split('_')[1][1:]); W.append((f[:-4], q, common.load_coords(os.path.join(OUT, f), q), 4))
    out = {}
    for label, q, S, C in W:
        rows = analyse(q, S, C, max_lines=25 if q >= 17 else (40 if q == 13 else None))
        if not rows:
            continue
        gaps = [r['h_min'] - r['h_need'] for r in rows]
        g2 = [r['greedy_min_gap'] for r in rows if r['greedy_min_gap'] is not None]
        sm = dict(label=label, q=q, C=C, s=len(S), lines=len(rows), min_gap_all=min(gaps), mean_hmin=round(np.mean([r['h_min'] for r in rows]), 2),
                  mean_hneed=round(np.mean([r['h_need'] for r in rows]), 2), min_gap_greedy=min(g2) if g2 else None,
                  mean_nM=round(np.mean([r['nM'] for r in rows]), 2), mean_nZ=round(np.mean([r['nZ'] for r in rows]), 1))
        out[label] = dict(summary=sm, rows=rows)
        print(json.dumps(sm), flush=True)
        json.dump(out, open(os.path.join(OUT, 's4_bezout_hmin.json'), 'w'), default=int)
    json.dump(out, open(os.path.join(OUT, 's4_bezout_hmin.json'), 'w'), default=int)
