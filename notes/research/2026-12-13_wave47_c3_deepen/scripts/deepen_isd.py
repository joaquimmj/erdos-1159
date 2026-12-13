"""Method 1 (usage extra: env CODE=C, WLO, WHI to scan weights WLO..WHI of C instead of hull):
 randomized information-set decoding (Lee-Brickell, p<=3) for weight-18 words of the
hull of the ternary code of PG(2,9); orbits of the words found under PGammaL(3,9) (closure under
generators); capture statistics. Usage: python3 deepen_isd.py ITER SEED"""
import sys, itertools, time, numpy as np
import deepen_pg9 as g

def systematic(Hm, perm):
    M = Hm[:, perm]
    R, piv = g.rref(M)
    return R, piv

def combos(k, pmax):
    out = []
    for p in range(1, pmax + 1):
        for S in itertools.combinations(range(k), p):
            for vals in itertools.product((1, 2), repeat=p - 1):
                m = np.zeros(k, dtype=np.int64); m[S[0]] = 1
                for s, v in zip(S[1:], vals): m[s] = v
                out.append(m)
    return np.array(out, dtype=np.int64)

def main():
    import os
    iters = int(sys.argv[1]); seed = int(sys.argv[2]); W = 18
    H, C, Cp = g.hull()
    if os.environ.get('CODE') == 'C': H = C
    WLO, WHI = int(os.environ.get('WLO', 18)), int(os.environ.get('WHI', 18))
    k = H.shape[0]
    hist = {}; low = {}
    rng = np.random.default_rng(seed)
    MS = combos(k, 3)
    found = set(); hits = 0; t0 = time.time()
    for it in range(iters):
        perm = rng.permutation(91)
        R, piv = systematic(H, perm)
        if len(piv) != k: continue
        words = (MS @ R) % 3                         # in permuted coordinates; scalar 1 on first nonzero
        wt = np.count_nonzero(words, axis=1)
        for x in wt[(wt >= WLO) & (wt <= WHI)]: hist[int(x)] = hist.get(int(x), 0) + 1
        for row in words[wt == W]:
            w = np.zeros(91, dtype=np.int64); w[perm] = row
            for sc in (1, 2):
                found.add(((sc * w) % 3).astype(np.int8).tobytes())
            hits += 1
        for x in wt[(wt > 0) & (wt < WLO)]: low[int(x)] = low.get(int(x), 0) + 1
    print('hits below WLO by weight:', dict(sorted(low.items())))
    print('hits by weight in [WLO,WHI]:', dict(sorted(hist.items())))
    print(f'iters {iters} hits {hits} distinct words {len(found)} time {time.time()-t0:.1f}s')
    np.save(sys.argv[3] if len(sys.argv) > 3 else 'isd_words.npy',
            np.array([np.frombuffer(b, dtype=np.int8) for b in sorted(found)]))

if __name__ == '__main__':
    main()
