"""Tangent structure of a point set S in PG(2,q): pencil counts, dual tangent set T*, Theorem-A slacks
(external notes (research/alteration, bf806bc), deficit.md), Reed-Muller tangent bound (memo Prop. 2.2),
greedy tangent cover (2-fold repair cost).

usage: python3 -B tangent_stats.py label p r spec_or_path [greedy_limit_q]
Appends one JSON line to out/tangent_stats.jsonl.
"""
import sys, json, math, os
import numpy as np
import tfield as T


def stats(label, p, r, spec, greedy_q=200):
    F = T.GF(p, r)
    q = F.q
    N = q * q + q + 1
    S = T.read_set(spec, F) if os.path.exists(spec) else T.model_set(F, spec)
    s = len(S)
    AP = T.all_points(F)
    ld = T.loads(F, AP[S])
    C = int(ld.max())
    hist = np.bincount(ld, minlength=C + 1)
    out = dict(label=label, q=q, prime=(r == 1), s=s, alpha=round(s / q, 4), minload=int(ld.min()), cap=C,
               hist={int(k): int(v) for k, v in enumerate(hist) if v})
    inS = np.zeros(N, dtype=bool); inS[S] = True
    tan = np.where(ld == 1)[0]
    t1 = len(tan)
    out['t1'] = t1; out['t1_over_q2'] = round(t1 / q ** 2, 4)
    tau = np.zeros(N, dtype=np.int64)
    po = None
    if t1:
        po = T.points_on(F, AP[tan])          # (t1, q+1) point indices
        tau = np.bincount(po.ravel(), minlength=N)
    tS = tau[S]; tQ = tau[~inS]
    out['tauS'] = dict(min=int(tS.min()), mean=round(float(tS.mean()), 2), max=int(tS.max()),
                       nonessential=int((tS == 0).sum()))
    ub = q + 1 - math.ceil((s - q - 1) / (C - 1))
    m, v = float(tQ.mean()), float(tQ.var())
    skew = float(((tQ - m) ** 3).mean() / v ** 1.5) if v > 0 else 0.0
    out['tauQ'] = dict(min=int(tQ.min()), mean=round(m, 2), max=int(tQ.max()), z0=int((tQ == 0).sum()),
                       ub=ub, dispersion=round(v / m, 3) if m else None, skew=round(skew, 3),
                       distinct=int(len(np.unique(tQ))))
    # Theorem A rows
    rows = []
    for t in range(2, C + 2):
        d = np.maximum(t - ld, 0)
        sig = int((d * (d + 1)).sum())
        e = math.isqrt(sig)
        rhs = min(1.0, (2 * t / (2 * t + 1)) * max(t + 0.5 - s / q, 0.0))
        appl = e < q - max(C, t)
        fin = (s + e - t * q) - (q / 2 - e / (2 * t))
        jens = max(t - s / q, 0) * (max(t - s / q, 0) + 1)
        rows.append(dict(t=t, Et=round(math.sqrt(sig) / q, 3), rhs=round(rhs, 3), applicable=bool(appl),
                         finite_slack=round(fin, 1), jensen=round(math.sqrt(jens), 3)))
    out['thmA'] = rows
    # Reed-Muller tangent bound
    if t1 and 2 * q - 1 <= s <= 3 * q - 3:
        out['rm_bound'] = math.ceil((3 * q - 1 - s) * q / (q - 1))
    # tangent cover
    tmax = int(tau.max()) if t1 else 0
    out['cover_lb_count'] = math.ceil(t1 / tmax) if t1 else 0
    out['cover_lb_ball'] = max(0, math.ceil(2.5 * (q + 1) - s))
    if t1 and q <= greedy_q:
        alive = np.ones(t1, dtype=bool)
        k = 0
        while alive.any():
            cnt = np.bincount(po[alive].ravel(), minlength=N)
            Q = int(cnt.argmax())
            alive &= ~(po == Q).any(axis=1)
            k += 1
        out['cover_greedy'] = k
    elif not t1:
        out['cover_greedy'] = 0
    return out


if __name__ == '__main__':
    label, p, r, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    gq = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    o = stats(label, p, r, spec, gq)
    os.makedirs('out', exist_ok=True)
    with open('out/tangent_stats.jsonl', 'a') as f:
        f.write(json.dumps(o) + '\n')
    print(json.dumps(o))
