"""Hypothesis H_p: n1 (tangent count per point) is, mod p, within Hamming distance o(p) of
kappa + sum_{j<=c} mu_j 1_{l_j} (c = O(1) lines).  Exact lower bound: delta_c >= delta_0 - c(p+1), where
delta_0 = N - max_kappa #{X : n1(X) = kappa mod p}.  Same for the integer version (free term beta*1_S).
Witnesses p = 7..61 (repo files) and random same-size subsets (5 per p); char-3 sets for contrast.
Usage: python3 deepen_hp.py -> ../data/deepen_hp.json
"""
import json, random
from collections import Counter
from pathlib import Path
import numpy as np
import pg, sets

OUT = Path(__file__).resolve().parent.parent / 'data' / 'deepen_hp.json'
WIT = [(7, 'results/q7_cap4.txt'), (11, 'results/q11_cap4.txt'), (13, 'results/q13_cap5.txt'),
       (17, 'results/q17_cap5.txt'), (19, 'results/q19_cap5.txt'),
       (23, 'drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt'),
       (29, 'drafts/barriers_note/witnesses/PG2_29_cap5_78pts.txt'),
       (37, 'notes/research/2026-12-12_wave32_mobius_helfgott/data/cap5_PG2_37_coords.txt'),
       (41, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt'),
       (47, 'notes/research/2026-12-12_wave32_mobius_helfgott/data/PG2_47_cap6_129pts.txt'),
       (61, 'notes/research/2026-12-10_wave2_eK_bulk/W2-eK-growth/cap6_PG2_61_coords.txt')]


def stats(P, S, mod):
    q = P.q; ind = P.indicator(S)
    x = P.loads(S)
    n1 = P.inc[x == 1].sum(0).astype(int)
    N = P.N
    d0 = N - Counter((n1 % mod).tolist()).most_common(1)[0][1]
    dz = N - Counter(n1[ind].tolist()).most_common(1)[0][1] - Counter(n1[~ind].tolist()).most_common(1)[0][1]
    return dict(N=N, cap=int(x.max()), minload=int(x.min()), delta0_modp=int(d0),
                LB3_modp=int(d0 - 3 * (q + 1)), delta0_Z=int(dz), LB3_Z=int(dz - 3 * (q + 1)),
                LB3_modp_over_p=round((d0 - 3 * (q + 1)) / q, 2), delta0_over_N=round(d0 / N, 3))


if __name__ == '__main__':
    res = []
    rng = random.Random(1)
    for p, f in WIT:
        P = pg.PG2(p); S = pg.load_set(P, f)
        r = dict(kind='witness', p=p, s=len(S), file=f.split('/')[-1]); r.update(stats(P, S, p)); res.append(r)
        print(r, flush=True)
        ctl = [stats(P, rng.sample(range(P.N), len(S)), p) for _ in range(5)]
        rc = dict(kind='random', p=p, s=len(S), delta0_modp=[c['delta0_modp'] for c in ctl],
                  LB3_modp_over_p=[c['LB3_modp_over_p'] for c in ctl], delta0_over_N=[c['delta0_over_N'] for c in ctl])
        res.append(rc); print(rc, flush=True)
    # characteristic 3 contrast: integer version off the three sides is exactly 0
    for q in (9, 27):
        P = pg.PG2(q); S = sets.S_A(P)
        r = dict(kind='S_A', p=q, s=len(S)); r.update(stats(P, S, 3))
        x = P.loads(S); n1 = P.inc[x == 1].sum(0).astype(int); ind = P.indicator(S)
        side = P.inc[[P.index(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]].any(0)
        r['n1_values_off_sides_inS'] = sorted(set(n1[~side & ind].tolist()))
        r['n1_values_off_sides_notS'] = sorted(set(n1[~side & ~ind].tolist()))
        res.append(r); print(r, flush=True)
    json.dump(res, open(OUT, 'w'), indent=1)
