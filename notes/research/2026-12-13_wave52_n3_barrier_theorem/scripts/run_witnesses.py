"""Theorem 1 decomposition N3 = 3 PhiE + PhiH - ovl + Rgen on the stored witnesses p = 59..193, cross-checked
against the exact N3 of wave 49 (out/main.jsonl there), plus controls at the same p: one random greedy (0..C)-set
of the witness size, the graphs y = x^k (k = 2, 3), and conic u (elation image of the conic).
usage: nice -n 19 python3 run_witnesses.py OUT.jsonl p [p ...]"""
import os, sys, json, time
import numpy as np
from engine import strata, dual_load, read_witness, all_loads

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
KC = os.path.join(REPO, 'notes/research/2026-12-12_wave24_kcensus/witnesses')
W49 = os.path.join(REPO, 'notes/research/2026-12-13_wave49_prime_t1_normalised/out/main.jsonl')


def wpath(p):
    return os.path.join(SW, 'p%d_K7.txt' % p) if p < 150 else os.path.join(KC, 'p%d_K8_kr_3.txt' % p)


def greedy(p, s, K, rng):
    m = np.arange(p)
    for _ in range(20):
        h = np.zeros((p, p), int); vert = np.zeros(p, int); S = []
        for i in rng.permutation(p * p):
            x, y = divmod(int(i), p)
            b = (y - m * x) % p
            if h[m, b].max() < K and vert[x] < K:
                h[m, b] += 1; vert[x] += 1; S.append((x, y, 1))
                if len(S) == s:
                    return S
    return None


def ref49():
    d = {}
    if os.path.exists(W49):
        for ln in open(W49):
            r = json.loads(ln)
            if r.get('kind') == 'witness':
                d[r['p']] = r['N3']
    return d


if __name__ == '__main__':
    out = open(sys.argv[1], 'a')
    rng = np.random.default_rng(5252)
    ref = ref49()
    for p in map(int, sys.argv[2:]):
        S = read_witness(wpath(p), p)
        L = all_loads(S, p)
        t0 = time.time()
        st = strata(dual_load(S, p))
        rec = dict(p=p, kind='witness', s=len(S), loads=[int(L.min()), int(L.max())], N3_w49=ref.get(p),
                   sec=round(time.time() - t0, 1), **st)
        out.write(json.dumps(rec) + '\n'); out.flush(); print(json.dumps(rec), flush=True)
        ctrl = {}
        g = greedy(p, len(S), int(L.max()), rng)
        if g:
            ctrl['greedy'] = g
        for k in (2, 3):
            ctrl['graph_x%d' % k] = [(x, pow(x, k, p), 1) for x in range(p)]
        con = [(x, x * x % p, 1) for x in range(p)]
        ctrl['conic_u_elation'] = sorted(set(con) | set((x, (x * x + 3 * x + 5) % p, 1) for x in range(p)))
        for name, T in ctrl.items():
            LT = all_loads(T, p)
            st = strata(dual_load(T, p))
            rec = dict(p=p, kind=name, s=len(T), loads=[int(LT.min()), int(LT.max())], **st)
            out.write(json.dumps(rec) + '\n'); out.flush(); print(json.dumps(rec), flush=True)
