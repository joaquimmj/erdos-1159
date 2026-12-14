"""Spectral / moment measurements of a point set S in PG(2,q).

moments          factorial load moments m_j = mean_l (L_l)_j and the ratios m_j / m_1^j
region           the (1..C) moment polygon in (u, v) = (m3/m1^3, m4/m1^4) at exact (m1, m2)
torus_spec       multiplicative Fourier analysis on the torus of a frame: max |f^|, H-energies of all
                 cyclic subgroups of the torus, multiplicative energy
singer_spec      Fourier analysis on Z_N through a Singer cycle
additive_spec    additive Fourier analysis on the affine chart of a frame
"""
import itertools
import subprocess
import os
import numpy as np
import pg

HERE = os.path.dirname(os.path.abspath(__file__))


def ff(a, j):
    out = np.ones_like(a, dtype=float)
    for i in range(j):
        out = out * (a - i)
    return out


def moments(P, S, J=6):
    L = P.loads(S).astype(float)
    m = [float(ff(L, j).mean()) for j in range(1, J + 1)]
    return L, m


def region(C, size, q, N=None):
    """Vertices (u,v) of the convex polygon of (m3/m1^3, m4/m1^4) over laws on {1..C} with the exact
    first two factorial moments of a set of this size. Returns list of vertices (ccw) or []."""
    if N is None:
        N = q * q + q + 1
    m1 = size * (q + 1) / N
    m2 = size * (size - 1) / N
    vals = np.arange(1, C + 1, dtype=float)
    pts = []
    for k in (1, 2, 3):
        for sup in itertools.combinations(range(C), k):
            A = np.array([[1.0] * k, [vals[i] for i in sup], [vals[i] * (vals[i] - 1) for i in sup]])
            b = np.array([1.0, m1, m2])
            sol, res, rk, _ = np.linalg.lstsq(A, b, rcond=None)
            if np.max(np.abs(A @ sol - b)) > 1e-9 or np.min(sol) < -1e-12:
                continue
            w = np.zeros(C)
            w[list(sup)] = sol
            u = float(w @ ff(vals, 3)) / m1 ** 3
            v = float(w @ ff(vals, 4)) / m1 ** 4
            pts.append((u, v))
    if not pts:
        return []
    pts = sorted(set((round(a, 12), round(b, 12)) for a, b in pts))
    if len(pts) <= 2:
        return pts
    # monotone chain hull
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p_ in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p_) <= 1e-15:
            lower.pop()
        lower.append(p_)
    for p_ in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p_) <= 1e-15:
            upper.pop()
        upper.append(p_)
    hull = lower[:-1] + upper[:-1]
    if len(hull) < 3:  # collinear: keep the two extremes
        return [pts[0], pts[-1]]
    return hull


def polydist(x, y, V):
    if not V:
        return float('inf')
    if len(V) == 1:
        return float(np.hypot(x - V[0][0], y - V[0][1]))
    def seg(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        l2 = dx * dx + dy * dy
        t = 0 if l2 == 0 else min(1, max(0, ((x - a[0]) * dx + (y - a[1]) * dy) / l2))
        return float(np.hypot(a[0] + t * dx - x, a[1] + t * dy - y))
    if len(V) >= 3:
        inside = all((V[(i + 1) % len(V)][0] - V[i][0]) * (y - V[i][1]) - (V[(i + 1) % len(V)][1] - V[i][1]) * (x - V[i][0]) >= -1e-15 for i in range(len(V)))
        if inside:
            return 0.0
        return min(seg(V[i], V[(i + 1) % len(V)]) for i in range(len(V)))
    return seg(V[0], V[1])


def random_frames(P, R, rng):
    fr = [(0, P.q * P.q, P.q * P.q + P.q)]
    while len(fr) < R + 1:
        a, b, c = (int(x) for x in rng.choice(P.N, 3, replace=False))
        if not P.collinear(a, b, c):
            fr.append((a, b, c))
    return fr


def torus_spec(P, S, V, min_order=3):
    F, q = P.F, P.q
    n = q - 1
    X, Y, Z = P.frame_coords(V)
    Sarr = np.asarray(S)
    x, y, z = X[Sarr], Y[Sarr], Z[Sarr]
    m = (x != 0) & (y != 0) & (z != 0)
    iz = F.inv[z[m]]
    a = F.log[F.mul[x[m], iz]]
    b = F.log[F.mul[y[m], iz]]
    f = np.zeros((n, n))
    np.add.at(f, (a, b), 1.0)
    ST = int(m.sum())
    if ST == 0:
        return None
    Fh = np.fft.fft2(f)
    Pw = np.abs(Fh) ** 2
    A = np.real(np.fft.ifft2(Pw))
    A = np.rint(A)
    Pw0 = Pw.copy()
    Pw0[0, 0] = 0
    maxF = float(np.sqrt(Pw0.max())) / ST
    flat = float(np.sqrt((n * n * ST - ST * ST) / (n * n - 1))) / ST
    orders, idx, starts = pg.cyclic_subgroups(n)
    sums = np.add.reduceat(A.ravel()[idx], starts)
    E = sums / (ST * orders)
    ok = orders >= min_order
    excess = (E - ST / (n * n)) * orders  # 1 at random level (approx)
    i1 = int(np.argmax(np.where(ok, excess, -1e9)))
    big = orders >= max(min_order, int(np.sqrt(n)))
    i2 = int(np.argmax(np.where(big, E, -1e9)))
    menergy = float((A ** 2).sum()) / ST ** 3
    thr = 0.25 * ST
    nlarge = int((np.sqrt(Pw0) >= thr).sum())
    return dict(ST=ST, maxF=maxF, flat=flat, ratioF=maxF / flat, ex_max=float(excess[i1]), ex_ord=int(orders[i1]),
                Ebig=float(E[i2]), Ebig_ord=int(orders[i2]), Ebig_rand=1.0 / orders[i2] + ST / n ** 2,
                menergy=menergy, menergy_rand=ST / n ** 2 + 2.0 / ST, nlarge=nlarge)


def additive_spec(P, S, V):
    F, q = P.F, P.q
    X, Y, Z = P.frame_coords(V)
    Sarr = np.asarray(S)
    x, y, z = X[Sarr], Y[Sarr], Z[Sarr]
    m = z != 0
    iz = F.inv[z[m]]
    u, w = F.mul[x[m], iz], F.mul[y[m], iz]
    f = np.zeros((q, q))
    np.add.at(f, (u, w), 1.0)
    SA = int(m.sum())
    if F.r == 1:
        Fh = np.fft.fft2(f)
    else:
        p, r = F.p, F.r
        g = f.reshape((p,) * (2 * r))
        Fh = np.fft.fftn(g).reshape(q, q)
    Pw = np.abs(Fh)
    Pw[0, 0] = 0
    return dict(SA=SA, maxA=float(Pw.max()) / SA, flatA=float(np.sqrt((q * q * SA - SA * SA) / (q * q - 1))) / SA)


def singer_spec(P, S, lab):
    N = P.N
    f = np.zeros(N)
    f[lab[np.asarray(S)]] = 1
    Fh = np.fft.fft(f)
    Pw = np.abs(Fh) ** 2
    s = len(S)
    flat = np.sqrt((N * s - s * s) / (N - 1))
    mx = float(np.sqrt(Pw[1:].max()))
    A = np.rint(np.real(np.fft.ifft(Pw)))
    best = (0.0, 1, 0.0)
    for d in pg.divisors(N):
        if d == 1 or d == N:
            continue
        H = np.arange(0, N, N // d)
        E = float(A[H].sum()) / (s * d)
        ex = (E - s / N) * d
        if ex > best[0]:
            best = (ex, d, E)
    return dict(maxS=mx / flat, sing_ex=best[0], sing_ord=best[1], sing_E=best[2])


def run_anneal(P, args_tail, seed, iters, T0, T1, mode):
    inp = [f"{P.N} {P.q + 1}", " ".join(map(str, P.Pl.ravel())), f"{mode} {seed} {iters} {T0} {T1}", args_tail]
    r = subprocess.run([os.path.join(HERE, "anneal")], input="\n".join(inp), capture_output=True, text=True)
    lines = r.stdout.strip().split("\n")
    obj = float(lines[0].split()[0])
    S = [int(t) for t in lines[1].split()] if len(lines) > 1 and lines[1].strip() else []
    return obj, S


def full_report(P, S, rng, R=20, lab=None):
    L, m = moments(P, S)
    out = dict(size=len(S), Lmin=int(L.min()), Lmax=int(L.max()), skew=int((L == 0).sum()))
    out.update({f"r{j}": m[j - 1] / m[0] ** j for j in range(3, 7)})
    best = None
    bestA = None
    for V in random_frames(P, R, rng):
        t = torus_spec(P, S, V)
        if t is None:
            continue
        if best is None:
            out.update({"std_" + k: t[k] for k in ("ratioF", "ex_max", "ex_ord", "Ebig", "Ebig_ord", "menergy")})
        if best is None or t["ex_max"] > best["ex_max"]:
            best = t
        a = additive_spec(P, S, V)
        if bestA is None or a["maxA"] > bestA["maxA"]:
            bestA = a
    out.update({"T_" + k: best[k] for k in best})
    out.update({"A_" + k: bestA[k] for k in bestA})
    if lab is not None:
        out.update(singer_spec(P, S, lab))
    return out
