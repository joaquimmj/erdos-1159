"""R_k statistics on stored prime (1..C)-sets (results/q*_cap*.txt) and on random cap-C controls.

For every centre P in S and every central collineation v -> v + l(v) P (l != 0, 1 + l(P) != 0) we compute
the number of nonfixed hits  h(P,l) = #{Q in S, Q != P : l(Q) != 0 and Q + l(Q) P in S}  (exhaustive, p^3 forms).
Reported:
  E        number of unordered pairs {P,Q} whose line has a third point of S (R_k <= E always);
  hmax     max over l of h(P,l), averaged / maximised over P;  hmean: mean of h(P,l) over all maps;
  U_k      = (1/2) sum_P min(deg P, sum of the k largest h(P,.))      -- upper bound for R_k;
  L_k      reciprocal pairs realised by a coordinated greedy choice of k maps per point -- lower bound.
A pair {P,Q} is reciprocal for lists L(P), L(Q) iff some l in L(P), m in L(Q) have l(Q) m(P) = 1 and
Q + l(Q) P in S (normalised lifts), as in reciprocal_axes.md (1) of the external notes.
Usage: python3 -B reciprocity_prime.py
"""
import sys, random, itertools
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[4]

def load(name):
    S = []
    for l in (ROOT / 'results' / name).read_text().splitlines():
        if l and not l.startswith('#'):
            S.append(tuple(map(int, l.split()[:3])))
    return S

def norm(v, p):
    i = max(k for k in range(3) if v[k] % p)          # last nonzero coordinate -> 1
    s = pow(v[i], -1, p)
    return tuple(x * s % p for x in v)

def line_spectrum(S, p):
    Sn = np.array(S)
    spec = {}
    for l in itertools.product(range(p), repeat=3):
        if not any(l) or norm(l, p) != l: continue
        k = int(((Sn @ np.array(l)) % p == 0).sum())
        spec[k] = spec.get(k, 0) + 1
    return dict(sorted(spec.items()))

def analyse(S, p, ks, rounds=3, seed=0, verbose=False):
    S = sorted({norm(v, p) for v in S}); n = len(S); idx = {v: i for i, v in enumerate(S)}
    Sn = np.array(S, dtype=np.int64)
    forms = np.array(list(itertools.product(range(p), repeat=3)), dtype=np.int64)     # p^3 x 3
    inv = [0] + [pow(c, -1, p) for c in range(1, p)]
    # good[P][Q][c] : Q + c P in S (c != 0)
    good = np.zeros((n, n, p), dtype=bool)
    for i, P in enumerate(S):
        for j, Q in enumerate(S):
            if i == j: continue
            for c in range(1, p):
                R = norm(tuple((Q[t] + c * P[t]) % p for t in range(3)), p)
                if R in idx: good[i, j, c] = True
    deg = good.any(axis=2).sum(axis=1)
    E = int(deg.sum()) // 2
    LQ = (forms @ Sn.T) % p                                # value l(Q) for all forms, all Q
    valid = np.ones((n, len(forms)), dtype=bool)
    hit = np.zeros((n, len(forms)), dtype=np.int16)
    ar = np.arange(n)
    for i in range(n):
        valid[i] = (LQ[:, i] != p - 1) & forms.any(axis=1)
        hit[i] = good[i][ar[None, :], LQ].sum(axis=1)
        hit[i][~valid[i]] = -1
    hmax = hit.max(axis=1)
    # does the richest central map at P preserve S as a set?
    pres = 0
    for i in range(n):
        l = forms[int(hit[i].argmax())]
        img = {norm(tuple(int((Q[t] + int(l @ np.array(Q)) * S[i][t]) % p) for t in range(3)), p) for Q in S}
        pres += (img == set(S))
    hmean = float(np.mean([hit[i][valid[i]].mean() for i in range(n)]))
    res = dict(p=p, n=n, E=E, hmax_mean=float(hmax.mean()), hmax_max=int(hmax.max()), hmean=hmean, pres=pres, U={}, L={})
    srt = -np.sort(-hit, axis=1)
    for k in ks:
        res['U'][k] = float(np.minimum(deg, srt[:, :k].sum(axis=1)).sum() / 2)
    # coordinated greedy lower bound
    rng = random.Random(seed)
    for k in ks:
        lists = [[] for _ in range(n)]
        def pick(i, want):
            """greedily choose k forms at centre i maximising further Q with want[Q, l(Q)] true."""
            w = want.copy(); chosen = []
            for _ in range(k):
                sc = w[ar[None, :], LQ].sum(axis=1); sc[~valid[i]] = -1
                b = int(sc.argmax())
                if sc[b] <= 0:
                    b = int(np.where(valid[i], hit[i], -1).argmax()) if not chosen else chosen[0]
                chosen.append(b)
                covered = w[ar, LQ[b]]
                w[covered, :] = False
            return chosen
        for i in range(n): lists[i] = pick(i, good[i])
        def count():
            c = 0
            for i in range(n):
                for j in range(i + 1, n):
                    ok = False
                    for a in lists[i]:
                        u = int(LQ[a, j])
                        if u == 0 or not good[i, j, u]: continue
                        for b in lists[j]:
                            if (u * int(LQ[b, i])) % p == 1: ok = True; break
                        if ok: break
                    c += ok
            return c
        best = count()
        for _ in range(rounds):
            order = list(range(n)); rng.shuffle(order)
            for i in order:
                want = np.zeros((n, p), dtype=bool)
                for j in range(n):
                    if j == i: continue
                    for b in lists[j]:
                        v = int(LQ[b, i])
                        if v and good[j, i, v] and good[i, j, inv[v]]: want[j, inv[v]] = True
                old = lists[i]
                lists[i] = pick(i, want)
            c = count()
            best = max(best, c)
        res['L'][k] = best
    return res

def random_cap_set(p, n, C, rng):
    """random n-set of PG(2,p) with at most C points per line (greedy rejection); not required to block."""
    pts = [v for v in itertools.product(range(p), repeat=3) if any(v) and norm(v, p) == v]
    lines = pts
    inc = {P: [i for i, l in enumerate(lines) if sum(a * b for a, b in zip(P, l)) % p == 0] for P in pts}
    load = [0] * len(lines); S = []
    rng.shuffle(pts)
    for P in pts:
        if len(S) == n: break
        if all(load[i] < C for i in inc[P]):
            S.append(P)
            for i in inc[P]: load[i] += 1
    return S

def show(tag, r, ks):
    n = r['n']
    print(f"{tag}: p={r['p']} n={n} E={r['E']} (E/C(n,2)={r['E']/(n*(n-1)/2):.2f}) "
          f"hmean={r['hmean']:.2f} hmax: mean_P={r['hmax_mean']:.2f} max_P={r['hmax_max']}; "
          f"centres whose richest map preserves S: {r['pres']}/{n}", flush=True)
    print("     k      : " + " ".join(f"{k:>7d}" for k in ks))
    print("     U_k/nk : " + " ".join(f"{r['U'][k]/(n*k):7.2f}" for k in ks))
    print("     L_k/nk : " + " ".join(f"{r['L'][k]/(n*k):7.2f}" for k in ks))
    print("     L_k/E  : " + " ".join(f"{r['L'][k]/r['E']:7.2f}" for k in ks), flush=True)

if __name__ == '__main__':
    ks = [1, 2, 3, 5, 8]
    rng = random.Random(1159)
    for name, p, C in (('q7_cap4.txt', 7, 4), ('q11_cap4.txt', 11, 4), ('q13_cap5.txt', 13, 5),
                       ('q17_cap5.txt', 17, 5), ('q19_cap5.txt', 19, 5)):
        S = load(name)
        print(f"== {name}: line spectrum {line_spectrum([norm(v,p) for v in S], p)}")
        r = analyse(S, p, ks)
        show('stored blocker ', r, ks)
        hm = []; hx = []; me = []
        for _ in range(3):
            T = random_cap_set(p, r['n'], C, rng)
            if len(T) < r['n']: continue
            c = analyse(T, p, [1], rounds=0)
            hm.append(c['hmax_mean']); hx.append(c['hmax_max']); me.append(c['hmean'])
        if hm:
            print(f"random cap-{C} control (same n, {len(hm)} samples): hmean={np.mean(me):.2f} "
                  f"hmax mean_P={np.mean(hm):.2f} max_P={max(hx)}", flush=True)
