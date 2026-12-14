"""Rich scalar-affine maps of cap-C sets: prime fields against F_{p^2}.

G = {x -> a x + b : a in F_q^*, b in F_q^2},  w(g) = |A ∩ gA|.
(1) checks the identity  sum_g w(g)(w(g)-1) = sum_h r_h^2  (r_h = ordered pairs of A in direction h);
(2) simulated annealing over cap-C sets A of AG(2,q), |A| = n, maximising  Phi = sum_{g != id} w(g)^4
    (a smooth proxy for "many rich maps"), for q = 23, 25, 47, 49; reports max w, N_tau = #{g != id : w >= tau n}.
The statement under test (rich_maps.md (1) of the external notes) is asymptotic; this only compares
how much partial affine symmetry a cap-C set can be given at neighbouring q, prime against p^2.
Usage: python3 -B rich_maps_fields.py [steps]
"""
import sys, random, math
import numpy as np

def make_field(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    if p == q:
        e = np.arange(q)
        add = (e[:, None] + e[None, :]) % q; mul = (e[:, None] * e[None, :]) % q
    else:
        assert p * p == q
        r = next(r for r in range(2, p) if pow(r, (p - 1) // 2, p) == p - 1)      # non-residue, w^2 = r
        a = np.arange(q) % p; b = np.arange(q) // p
        add = ((a[:, None] + a[None, :]) % p) + p * ((b[:, None] + b[None, :]) % p)
        mul = ((a[:, None] * a[None, :] + r * b[:, None] * b[None, :]) % p) \
            + p * ((a[:, None] * b[None, :] + b[:, None] * a[None, :]) % p)
    neg = np.array([int(np.where(add[x] == 0)[0][0]) for x in range(q)])
    inv = np.array([0] + [int(np.where(mul[x] == 1)[0][0]) for x in range(1, q)])
    return dict(q=q, p=p, add=add, mul=mul, neg=neg, inv=inv, sub=add[:, neg])

def w_all(F, X, Y):
    """w[a-1, b1 + q b2] for all a != 0, b: number of (x,y) in A^2 with y = a x + b."""
    q = F['q']; mul, sub = F['mul'], F['sub']
    a = np.arange(1, q)
    ax = mul[a[:, None], X[None, :]]; ay = mul[a[:, None], Y[None, :]]            # (q-1, n)
    b1 = sub[X[None, :, None], ax[:, None, :]]                                     # y - a x : (q-1, n, n)
    b2 = sub[Y[None, :, None], ay[:, None, :]]
    code = (a[:, None, None] - 1) * q * q + b1 + q * b2
    return np.bincount(code.ravel(), minlength=(q - 1) * q * q).reshape(q - 1, q * q)

def directions(F, X, Y):
    q = F['q']; mul, sub, inv = F['mul'], F['sub'], F['inv']
    dx = sub[X[:, None], X[None, :]]; dy = sub[Y[:, None], Y[None, :]]
    s = np.where(dx != 0, mul[dy, inv[dx]], q)
    off = ~np.eye(len(X), dtype=bool)
    return np.bincount(s[off], minlength=q + 1)

def stats(F, X, Y):
    q = F['q']; n = len(X)
    W = w_all(F, X, Y).astype(np.int64)
    r = directions(F, X, Y).astype(np.int64)
    assert int((W * (W - 1)).sum()) == int((r * r).sum()), "direction identity fails"
    assert int(W.sum()) == n * n * (q - 1)
    W[0, 0] = 0                                                                     # drop the identity
    return dict(maxw=int(W.max()), N2=int((W >= n / 2).sum()), N3=int((W >= n / 3).sum()),
                N4=int((W >= n / 4).sum()), phi=int((W ** 4).sum()),
                maxtrans=int(W[0].max()), maxdir=int(r.max()))

def cap_ok(F, X, Y, x, y, C, skip=-1):
    """would adding (x,y) to A (ignoring index skip) keep at most C points on every line?"""
    q = F['q']; mul, sub, inv = F['mul'], F['sub'], F['inv']
    m = np.ones(len(X), dtype=bool)
    if skip >= 0: m[skip] = False
    dx = sub[X[m], x]; dy = sub[Y[m], y]
    if np.any((dx == 0) & (dy == 0)): return False
    s = np.where(dx != 0, mul[dy, inv[dx]], q)
    return np.bincount(s, minlength=q + 1).max() <= C - 1

def greedy(F, n, C, rng):
    q = F['q']; X = np.zeros(0, dtype=np.int64); Y = np.zeros(0, dtype=np.int64)
    tries = 0
    while len(X) < n:
        x, y = rng.randrange(q), rng.randrange(q); tries += 1
        if tries > 200000: raise RuntimeError("greedy stuck")
        if cap_ok(F, X, Y, x, y, C):
            X = np.append(X, x); Y = np.append(Y, y)
    return X, Y

def phi(F, X, Y):
    W = w_all(F, X, Y).astype(np.int64); W[0, 0] = 0
    return int((W ** 4).sum())

def anneal(F, n, C, steps, rng):
    q = F['q']
    X, Y = greedy(F, n, C, rng)
    cur = phi(F, X, Y); best = cur; bX, bY = X.copy(), Y.copy()
    T0 = 0.02 * cur
    for it in range(steps):
        T = T0 * (1 - it / steps) + 1e-9
        i = rng.randrange(n); x, y = rng.randrange(q), rng.randrange(q)
        if not cap_ok(F, X, Y, x, y, C, skip=i): continue
        ox, oy = X[i], Y[i]; X[i], Y[i] = x, y
        cand = phi(F, X, Y)
        if cand >= cur or rng.random() < math.exp((cand - cur) / T):
            cur = cand
            if cur > best: best = cur; bX, bY = X.copy(), Y.copy()
        else:
            X[i], Y[i] = ox, oy
    return bX, bY

def subgroup_lines(q):
    """every additive subgroup of order p of F_q^2 (q = p^2) is a set of p collinear points:
    {k v : k in F_p} lies on the F_q-line through 0 and v."""
    F = make_field(q); p = F['p']; mul = F['mul']
    for v1 in range(q):
        for v2 in range(q):
            if not (v1 or v2): continue
            pts = {(int(mul[k, v1]), int(mul[k, v2])) for k in range(p)}       # prime subfield = indices 0..p-1
            assert len(pts) == p
            # collinear with the origin: x * v2 = y * v1
            assert all(mul[x, v2] == mul[y, v1] for x, y in pts)
    print(f"q={q}: all {(q*q-1)//(p-1)} additive subgroups of order {p} in F_q^2 are {p} collinear points", flush=True)

if __name__ == '__main__':
    for qq in (25, 49): subgroup_lines(qq)
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    rng = random.Random(1159); C = 4
    print(f"cap C={C}, annealing steps={steps}; columns: q n | random start: maxw N(n/2) N(n/3) N(n/4) |"
          f" annealed: maxw maxtranslation N(n/2) N(n/3) N(n/4) Phi/n^4", flush=True)
    for q in (23, 25, 47, 49):
        F = make_field(q)
        for n in (q, (3 * q) // 2):
            for rep in range(2):
                X0, Y0 = greedy(F, n, C, rng); s0 = stats(F, X0, Y0)
                X, Y = anneal(F, n, C, steps if q < 40 else steps // 3, rng); s = stats(F, X, Y)
                print(f"q={q:2d} n={n:2d} | {s0['maxw']:2d} {s0['N2']:3d} {s0['N3']:3d} {s0['N4']:4d} | "
                      f"{s['maxw']:2d} {s['maxtrans']:2d} {s['N2']:3d} {s['N3']:3d} {s['N4']:4d} "
                      f"{s['phi']/n**4:8.3f}", flush=True)
