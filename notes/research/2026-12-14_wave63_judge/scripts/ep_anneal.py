"""Judge wave 63: numerical probe of statement E_p(C) (wave63_direct memo).
Simulated annealing for U in PG(2,p), |U| = n, max line load <= C, maximising the number of
collinear triples T3 = sum_L C(k_L,3). Reports T3/p^2 and the richest conic among sampled
5-point conics (dispersion proxy).
usage: python3 ep_anneal.py p n C iters seed
"""
import sys, json, time
import numpy as np

def norm_idx(x, y, z, p):
    x %= p; y %= p; z %= p
    out = np.empty(x.shape, dtype=np.int64)
    m = z != 0
    iz = np.array([pow(int(t), p - 2, p) for t in z[m]], dtype=np.int64) if m.any() else np.zeros(0, np.int64)
    out[m] = ((x[m] * iz) % p) * p + (y[m] * iz) % p
    m2 = (~m) & (y != 0)
    iy = np.array([pow(int(t), p - 2, p) for t in y[m2]], dtype=np.int64) if m2.any() else np.zeros(0, np.int64)
    out[m2] = p * p + (x[m2] * iy) % p
    m3 = (~m) & (y == 0)
    out[m3] = p * p + p
    return out

def plane(p):
    N = p * p + p + 1
    X = np.zeros(N, np.int64); Y = np.zeros(N, np.int64); Z = np.zeros(N, np.int64)
    a = np.arange(p * p); X[:p*p] = a // p; Y[:p*p] = a % p; Z[:p*p] = 1
    X[p*p:p*p+p] = np.arange(p); Y[p*p:p*p+p] = 1; X[N-1] = 1
    pts = np.stack([X, Y, Z], 1)
    # points on line i (line coords = pts[i])
    lp = np.zeros((N, p + 1), np.int64)
    t = np.arange(p)
    for i in range(N):
        a_, b_, c_ = (int(v) for v in pts[i])
        # two independent solutions of a x + b y + c z = 0
        if c_ != 0:
            ic = pow(c_, p - 2, p)
            u = np.array([1, 0, (-a_ * ic) % p]); v = np.array([0, 1, (-b_ * ic) % p])
        elif b_ != 0:
            ib = pow(b_, p - 2, p)
            u = np.array([1, (-a_ * ib) % p, 0]); v = np.array([0, 0, 1])
        else:
            u = np.array([0, 1, 0]); v = np.array([0, 0, 1])
        xs = u[0] + t * v[0]; ys = u[1] + t * v[1]; zs = u[2] + t * v[2]
        lp[i, :p] = norm_idx(xs, ys, zs, p)
        lp[i, p] = norm_idx(np.array([v[0]]), np.array([v[1]]), np.array([v[2]]), p)[0]
    pl = [[] for _ in range(N)]
    for i in range(N):
        for q in lp[i]:
            pl[q].append(i)
    pl = np.array(pl, np.int64)
    return pts, lp, pl

def conic_max(U, pts, p, trials, rng):
    """richest conic through 5 random points of U (sampled)."""
    P = pts[U]
    def mon(Q):
        x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]
        return np.stack([x*x, y*y, z*z, x*y, x*z, y*z], 1) % p
    M = mon(P)
    best = 0
    for _ in range(trials):
        s = rng.choice(len(U), 5, replace=False)
        A = M[s].copy()
        # nullspace mod p by Gaussian elimination
        A = A % p; r = 0; piv = []
        for c in range(6):
            pr = None
            for i in range(r, 5):
                if A[i, c] % p: pr = i; break
            if pr is None: continue
            A[[r, pr]] = A[[pr, r]]
            A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
            for i in range(5):
                if i != r and A[i, c]:
                    A[i] = (A[i] - A[i, c] * A[r]) % p
            piv.append(c); r += 1
        if r < 5: continue
        free = [c for c in range(6) if c not in piv][0]
        vec = np.zeros(6, np.int64); vec[free] = 1
        for i, c in enumerate(piv):
            vec[c] = (-A[i, free]) % p
        cnt = int(((M @ vec) % p == 0).sum())
        best = max(best, cnt)
    return best

def run(p, n, C, iters, seed):
    rng = np.random.default_rng(seed)
    pts, lp, pl = plane(p)
    N = len(pts)
    W = 6.0
    def f(k):
        k = np.asarray(k, dtype=np.float64)
        return k*(k-1)*(k-2)/6.0 - W*np.maximum(0, k-C)*(1+np.maximum(0, k-C))
    inU = np.zeros(N, bool)
    U = rng.choice(N, n, replace=False); inU[U] = True
    U = list(U)
    load = np.zeros(N, np.int64)
    for q in U: load[pl[q]] += 1
    T0, T1 = 2.0, 0.02
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        j = rng.integers(n); a = U[j]
        b = int(rng.integers(N))
        if inU[b]: continue
        la = pl[a]; lb = pl[b]
        d1 = float((f(load[la]-1) - f(load[la])).sum())
        load[la] -= 1
        d2 = float((f(load[lb]+1) - f(load[lb])).sum())
        d = d1 + d2
        if d >= 0 or rng.random() < np.exp(d / T):
            load[lb] += 1; inU[a] = False; inU[b] = True; U[j] = b
        else:
            load[la] += 1
    k = load
    T3 = int((k*(k-1)*(k-2)//6).sum())
    over = int(np.maximum(0, k - C).sum())
    cm = conic_max(np.array(U), pts, p, 300, rng)
    return dict(p=p, n=n, C=C, iters=iters, seed=seed, T3=T3, T3_over_p2=T3/p/p,
                maxload=int(k.max()), overload=over, conic_max_sampled=cm,
                frac_pairs_on_rich=3*int((k*(k-1)//2*(k>=3)).sum())/3/(n*(n-1)/2))

if __name__ == '__main__':
    p, n, C, iters, seed = map(int, sys.argv[1:6])
    t = time.time()
    r = run(p, n, C, iters, seed); r['secs'] = round(time.time()-t, 1)
    print(json.dumps(r), flush=True)
