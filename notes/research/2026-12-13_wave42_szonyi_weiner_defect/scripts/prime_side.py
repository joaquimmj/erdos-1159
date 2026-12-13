"""Prime side of the lens.

For each (1..C)-set S in PG(2,p), p prime:
 (a) mod-p 'k mod p' hypothesis for every load-defined dual multiset M_g = sum_L g(x_L)[L]:
     G(X) = sum_j g(j) n_j(X); modulo p and the two linear relations this is a combination of C-2 of the n_j.
     delta_min = min over g (projective, nonlinear part != 0) and k of #{X : G(X) != k mod p};
     compared with N and with the Szonyi-Weiner Thm 1.1 bound (sqrt(p)/2)(p+1).
 (b) defect-weighted multiset M_e (w(2)=2, w(3)=1 for C=4): mass 2t2+t3, fold = min_X e_X, versus the
     Ball-type size (t+1/2)(p+1) needed to force a full dual line.
 (c) concentration of defect lines: d_X = #defect lines through X; top values / (p+1); histogram.
 (d) ternary line code of PG(2,p): rank of the incidence matrix over F_3.
 (e) k = 0 branch: #outside points with e_Q = r.
Output: ../data/prime_side.json
"""
import json, itertools, math, sys, time
from pathlib import Path
import numpy as np
import pg, sets

OUT = Path(__file__).resolve().parent.parent / 'data'


def rank_mod(M, r):
    A = (M.astype(np.int64) % r).copy()
    n, m = A.shape; rk = 0
    for c in range(m):
        piv = None
        for i in range(rk, n):
            if A[i, c] % r:
                piv = i; break
        if piv is None:
            continue
        A[[rk, piv]] = A[[piv, rk]]
        inv = pow(int(A[rk, c]), -1, r)
        A[rk] = (A[rk] * inv) % r
        nz = np.nonzero(A[:, c])[0]
        for i in nz:
            if i != rk:
                A[i] = (A[i] - A[i, c] * A[rk]) % r
        rk += 1
    return rk


def analyse(P, S, name):
    p = P.q; N = P.N
    x = P.loads(S); C = int(x.max()); s = len(S)
    assert x.min() >= 1
    inS = P.indicator(S)
    n = {j: P.inc[x == j].sum(0).astype(np.int64) for j in range(1, C + 1)}
    rec = dict(name=name, p=p, C=C, s=s, N=N, t={j: int((x == j).sum()) for j in range(1, C + 1)})
    # (a) choose nonlinear basis: drop j = 2 and j = C (2x2 system [[1,1],[2,C]] has det C-2, invertible mod p if p | C-2 fails)
    basis = [j for j in range(1, C + 1) if j not in (2, C)]
    assert (C - 2) % p != 0
    V = np.stack([n[j] % p for j in basis])          # (C-2) x N
    best = (N + 1, None, None)
    dims = len(basis)
    # projective enumeration of gamma in F_p^dims \ 0
    for g in itertools.product(range(p), repeat=dims):
        nz = [c for c in g if c]
        if not nz or nz[0] != 1:
            continue
        G = (np.array(g, dtype=np.int64) @ V) % p
        cnt = np.bincount(G, minlength=p)
        k = int(cnt.argmax()); delta = N - int(cnt[k])
        if delta < best[0]:
            best = (delta, g, k)
    rec['delta_min'] = best[0]; rec['delta_gamma'] = dict(zip(map(str, basis), best[1])); rec['delta_k'] = best[2]
    rec['sw11_bound'] = round(math.sqrt(p) / 2 * (p + 1), 1)
    rec['delta_min_over_N'] = round(best[0] / N, 3)
    if C == 4:
        e = 2 * n[2] + n[3]
        G = e % p
        cnt = np.bincount(G, minlength=p)
        rec['delta_defect_weight'] = int(N - cnt.max())
        rec['Me_mass'] = int(2 * rec['t'][2] + rec['t'][3])
        fold = int(e.min()); rec['Me_fold'] = fold
        rec['Me_ball_size'] = (fold + 0.5) * (p + 1)
        T = s - p - 1; r = (-T) % 3
        out = ~inS
        rec['r'] = r; rec['k'] = int((e[out].min() - r) // 3)
        rec['n_k0_points'] = int((out & (e == r)).sum())
        # mod-3 identity holds in every plane: e_X = 4(q+1) - s - q[X] - 3 n1(X)
        rec['mod3_identity_ok'] = bool(np.all(e == 4 * (p + 1) - s - p * inS.astype(int) - 3 * n[1]))
        d = n[2] + n[3]
        defect_mask = (x == 2) | (x == 3)
    else:
        d = sum(n[j] for j in range(2, C))
        defect_mask = (x > 1) & (x < C)
    top = np.sort(d)[::-1][:4]
    rec['d_top4'] = [int(a) for a in top]; rec['d_top_over_p1'] = round(float(top[0]) / (p + 1), 3)
    rec['d_mean'] = round(float(d.mean()), 3); rec['d_var'] = round(float(d.var()), 3)
    vals, cnt = np.unique(d, return_counts=True)
    rec['d_hist'] = {int(a): int(c) for a, c in zip(vals, cnt)}
    rec['F_defect_lines'] = int(defect_mask.sum())
    return rec


def main():
    t0 = time.time()
    res = []
    jobs = [(7, 'results/q7_cap4.txt'), (11, 'results/q11_cap4.txt'), (13, 'results/q13_cap5.txt'),
            (17, 'results/q17_cap5.txt'), (19, 'results/q19_cap5.txt')]
    for f in ('q7_cap4_k5_s16.txt', 'q7_cap4_k5_s17.txt', 'q7_cap4_k6_s19.txt', 'q7_cap4_k6_s20.txt'):
        jobs.append((7, 'results/test_sets/' + f))
    planes = {}
    for p, path in jobs:
        P = planes.setdefault(p, pg.PG2(p))
        res.append(analyse(P, pg.load_set(P, path), path.split('/')[-1]))
        print(res[-1]['name'], round(time.time() - t0, 1), file=sys.stderr)
    # annealed cap-4 sets at p = 5, 7 (several sizes), for the C = 4 statistics
    for p, sizes in ((5, (10, 11, 12, 13)), (7, (14, 15, 16, 17, 18, 19))):
        P = planes.setdefault(p, pg.PG2(p))
        for size in sizes:
            for seed in range(2):
                S = sets.anneal(P, 4, size, seed=seed, steps=200000)
                if S is not None:
                    res.append(analyse(P, S, f'anneal(p={p},s={size},seed={seed})'))
        print('anneal', p, round(time.time() - t0, 1), file=sys.stderr)
    ranks = {}
    for p in (5, 7, 11, 13, 17, 19):
        P = planes.setdefault(p, pg.PG2(p))
        ranks[p] = dict(N=P.N, rank_F3=rank_mod(P.inc, 3), p_plus_1_mod3=(p + 1) % 3)
    print('ranks', ranks, file=sys.stderr)
    json.dump(dict(sets=res, f3_ranks=ranks), open(OUT / 'prime_side.json', 'w'), indent=1, default=str)
    for r in res:
        print({k: r[k] for k in r if k != 'd_hist'})
    print(ranks)


if __name__ == '__main__':
    main()
