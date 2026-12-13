# Independent test of Prop 3.6's reading: subsets of k general cubic graphs, greedily thinned to loads <= K.
import sys, numpy as np
def run(p, k, K, seed):
    rng = np.random.default_rng(seed)
    X = np.arange(p)
    pts = set()
    for i in range(k):
        a = rng.integers(1, p); b, c, d = rng.integers(0, p, 3)
        Y = (a*X**3 + b*X**2 + c*X + d) % p
        pts |= set(zip(X.tolist(), Y.tolist()))
    pts = np.array(sorted(pts))           # affine points; plus O=(0:1:0) kept always
    n = len(pts); NL = p*p + p + 1
    ms = np.arange(p)
    # line ids through each affine point: non-vertical m*p + (y - m x), vertical p*p + x
    inc = np.empty((n, p+1), np.int64)
    inc[:, :p] = ms[None, :]*p + (pts[:, 1:2] - ms[None, :]*pts[:, 0:1]) % p
    inc[:, p] = p*p + pts[:, 0]
    alive = np.ones(n, bool)
    def loads():
        L = np.bincount(inc[alive].ravel(), minlength=NL)
        L[p*p:p*p+p] += 1; L[p*p+p] += 1      # O on vertical lines and line at infinity
        return L
    L = loads()
    skew0 = (L == 0).sum()/NL; max0 = L.max()
    while True:
        over = L > K
        if not over.any(): break
        crit = L == 1
        sc = over[inc].sum(1) - 3*crit[inc].sum(1)
        sc[~alive] = -10**9
        i = int(np.argmax(sc)); alive[i] = False
        np.subtract.at(L, inc[i], 1)
    return skew0, max0, (L == 0).sum()/NL, L.max(), n, alive.sum()+1
if __name__ == '__main__':
    p = int(sys.argv[1]); K = int(sys.argv[2])
    for k in map(int, sys.argv[3].split(',')):
        for seed in range(2):
            s0, m0, s1, m1, n, n1 = run(p, k, K, seed)
            print(f"p={p} K={K} k={k} seed={seed}: full Gamma skew={s0:.4f} (3^-k={3.0**-k:.4f}) maxload={m0}; thinned |S|={n1}/{n+1} maxload={m1} skew={s1:.4f}", flush=True)
