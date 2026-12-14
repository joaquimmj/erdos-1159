# Better thinning: greedy removal by excess, then add-back of removed points that create no overload,
# then a short swap local search; reports min skew fraction of a subset of k cubic graphs with loads <= K.
import sys, numpy as np
def build(p, k, seed):
    rng = np.random.default_rng(seed); X = np.arange(p); pts = set()
    for i in range(k):
        a = rng.integers(1, p); b, c, d = rng.integers(0, p, 3)
        pts |= set(zip(X.tolist(), ((a*X**3 + b*X**2 + c*X + d) % p).tolist()))
    pts = np.array(sorted(pts)); ms = np.arange(p)
    inc = np.empty((len(pts), p+1), np.int64)
    inc[:, :p] = ms[None, :]*p + (pts[:, 1:2] - ms[None, :]*pts[:, 0:1]) % p
    inc[:, p] = p*p + pts[:, 0]
    return inc
def run(p, k, K, seed, iters=4000):
    rng = np.random.default_rng(100+seed)
    inc = build(p, k, seed); n = len(inc); NL = p*p+p+1
    alive = np.ones(n, bool)
    L = np.bincount(inc.ravel(), minlength=NL); L[p*p:] += 1
    while (L > K).any():
        ex = np.maximum(L-K, 0); sc = ex[inc].sum(1) - 2*(L == 1)[inc].sum(1); sc[~alive] = -10**9
        i = int(np.argmax(sc)); alive[i] = False; np.subtract.at(L, inc[i], 1)
    def addback():
        changed = True
        while changed:
            changed = False
            dead = np.nonzero(~alive)[0]
            ok = dead[(L[inc[dead]] < K).all(1)]
            if len(ok):
                # add those that reduce skew most first, one at a time
                gain = (L[inc[ok]] == 0).sum(1); j = ok[int(np.argmax(gain))]
                alive[j] = True; np.add.at(L, inc[j], 1); changed = True
    addback()
    best = (L == 0).sum()
    # swap search: remove a random alive point whose lines have no load-1 (skew-neutral) or small cost, then add-back
    for t in range(iters):
        al = np.nonzero(alive)[0]; i = rng.choice(al)
        cost = (L[inc[i]] == 1).sum()
        if cost > 1: continue
        alive[i] = False; np.subtract.at(L, inc[i], 1); addback()
        s = (L == 0).sum()
        if s <= best: best = s
        else:
            pass
    assert L.max() <= K and L.min() >= 0
    return best/NL, alive.sum()+1, n+1
if __name__ == '__main__':
    p, K = int(sys.argv[1]), int(sys.argv[2]); it = int(sys.argv[4])
    for k in map(int, sys.argv[3].split(',')):
        for seed in range(int(sys.argv[5]) if len(sys.argv)>5 else 2):
            s, m, n = run(p, k, K, seed, it)
            print(f"p={p} K={K} k={k} seed={seed}: subset {m}/{n} pts, loads<= {K}, skew={s:.4f}  (3^-k={3.0**-k:.4f})", flush=True)
