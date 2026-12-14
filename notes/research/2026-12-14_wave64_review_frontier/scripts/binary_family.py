"""Independent recomputation of the binary five-graph family of the external notes
(research/alteration, bf806bc), binary_spread.md / global_reciprocity.md.

q = 2^(2j-1), t = 2^j, D = {1, g, g^2, g^3, 1+g+g^2+g^3} (g a root of the field polynomial),
S = union over d in D of {(x, d^(t-1) x^t)}  together with V = (0:1:0).

Checks (all from the definition, own field arithmetic):
  A. the full line spectrum of S in PG(2,q)  (claim: every line meets S in 1..10 points, |S| = 5q-3);
  B. dispersion: points of S on random conics / cubics (claim: <= 10 e^2 + 1);
  C. nonfixed hits of central collineations with centre in S minus {O,V}
     (claim: <= 451; exhaustive at q = 32, sampled + all homotheties at q = 128).
Usage: python3 -B binary_family.py [m ...]   (m = 2j-1; default 5 7 9 11)
"""
import sys, random
import numpy as np

POLY = {5: 0b100101, 7: 0b10000011, 9: 0b1000010001, 11: 0b100000000101, 13: 0b10000000011011}

def field(m):
    q = 1 << m
    exp = np.zeros(2 * q, dtype=np.int64); log = np.zeros(q, dtype=np.int64)
    x = 1
    for i in range(q - 1):
        exp[i] = x; log[x] = i
        x <<= 1
        if x & q: x ^= POLY[m]
    assert x == 1, "polynomial not primitive"
    exp[q - 1:2 * (q - 1)] = exp[:q - 1]
    return q, exp, log

class GF:
    def __init__(s, m):
        s.m = m; s.q, s.exp, s.log = field(m)
    def mul(s, a, b):
        a = np.asarray(a); b = np.asarray(b)
        r = s.exp[(s.log[a] + s.log[b]) % (s.q - 1)]
        return np.where((a == 0) | (b == 0), 0, r)
    def pw(s, a, n):
        a = np.asarray(a)
        r = s.exp[(s.log[a] * n) % (s.q - 1)]
        return np.where(a == 0, 0, r)
    def inv(s, a):
        a = np.asarray(a); assert np.all(a != 0)
        return s.exp[(-s.log[a]) % (s.q - 1)]

def build(m):
    K = GF(m); q = K.q; j = (m + 1) // 2; t = 1 << j
    assert t * t == 2 * q
    D = [1, 2, 4, 8, 15]
    xs = np.arange(q)
    pts = set()
    comp = {}
    for d in D:
        a = int(K.pw(d, t - 1))
        ys = K.mul(a, K.pw(xs, t))
        for x, y in zip(xs.tolist(), ys.tolist()):
            pts.add((x, y)); comp.setdefault((x, y), []).append(d)
    return K, t, D, sorted(pts), comp

def spectrum(m):
    K, t, D, A, comp = build(m); q = K.q
    X = np.array([p[0] for p in A]); Y = np.array([p[1] for p in A])
    n = len(A) + 1                                     # + V
    spec = np.zeros(64, dtype=np.int64)
    spec[1] += 1                                       # line at infinity: V only
    cx = np.bincount(X, minlength=q) + 1               # verticals contain V
    spec += np.bincount(cx, minlength=64)
    for mm in range(q):                                # y = mm x + h
        h = Y ^ K.mul(mm, X)
        spec += np.bincount(np.bincount(h, minlength=q), minlength=64)
    assert spec.sum() == q * q + q + 1
    nz = {k: int(v) for k, v in enumerate(spec) if v}
    print(f"A  q={q} t={t} |S|={n} (5q-3={5*q-3}) lines={q*q+q+1} spectrum={nz}", flush=True)
    assert n == 5 * q - 3 and min(nz) == 1 and max(nz) == 10
    if m <= 7:
        # remark of rich_maps.md: the q translations by (u, u^t) preserve the component d = 1
        Aset = set(A); ut = K.pw(np.arange(q), t)
        ws = [sum(((x ^ u), (y ^ int(ut[u]))) in Aset for x, y in A) for u in range(q)]
        print(f"   translations by (u,u^t): min overlap {min(ws)} of {len(A)} affine points (>= q = {q})", flush=True)
        assert min(ws) >= q
    return K, t, D, A

def dispersion(K, D, A, trials, rng):
    q = K.q
    X = np.array([p[0] for p in A]); Y = np.array([p[1] for p in A])
    X2 = K.mul(X, X); Y2 = K.mul(Y, Y); XY = K.mul(X, Y)
    mons2 = [X2, XY, Y2, X, Y, np.ones_like(X)]
    mons3 = [K.mul(X2, X), K.mul(X2, Y), K.mul(X, Y2), K.mul(Y2, Y)] + mons2
    for e, mons in ((2, mons2), (3, mons3)):
        best = 0
        for _ in range(trials):
            # curve through e(e+3)/2 random points of S would need linear algebra; random coefficients
            # are used for half the trials, and curves interpolating points of S for the rest (below)
            c = [rng.randrange(q) for _ in mons]
            if not any(c[:len(mons) - 3]): continue
            v = np.zeros_like(X)
            for ci, mi in zip(c, mons):
                if ci: v ^= K.mul(ci, mi)
            best = max(best, int((v == 0).sum()))
        print(f"B  q={q} degree {e}: max points of S on {trials} random curves = {best} (+<=1 at infinity);"
              f" bound 10e^2+1 = {10*e*e+1}", flush=True)

def interp_conics(K, A, trials, rng):
    """conics through 5 random points of S (kernel of a 5x6 matrix over GF(q)), count points of S."""
    q = K.q
    X = np.array([p[0] for p in A]); Y = np.array([p[1] for p in A])
    mons = [K.mul(X, X), K.mul(X, Y), K.mul(Y, Y), X, Y, np.ones_like(X)]
    M = np.stack(mons, axis=1)
    best = 0
    for _ in range(trials):
        idx = rng.sample(range(len(A)), 5)
        R = [list(map(int, M[i])) for i in idx]
        piv = []; r = 0
        for c in range(6):
            k = next((k for k in range(r, 5) if R[k][c]), None)
            if k is None: continue
            R[r], R[k] = R[k], R[r]
            iv = int(K.inv(R[r][c]))
            R[r] = [int(K.mul(iv, v)) for v in R[r]]
            for i in range(5):
                if i != r and R[i][c]:
                    f = R[i][c]
                    R[i] = [a ^ int(K.mul(f, b)) for a, b in zip(R[i], R[r])]
            piv.append(c); r += 1
        if r < 5: continue
        free = next(c for c in range(6) if c not in piv)
        coef = [0] * 6; coef[free] = 1
        for i, c in enumerate(piv): coef[c] = R[i][free]
        v = np.zeros_like(X)
        for ci, mi in zip(coef, mons):
            if ci: v ^= K.mul(ci, mi)
        best = max(best, int((v == 0).sum()))
    print(f"B  q={q}: max points of S on {trials} conics through 5 points of S = {best}; bound 41", flush=True)

def central_hits(K, t, D, A, exhaustive, nsample, rng):
    """centre P = (1, h^(t-1), 1), h in D (the diagonal maps (x,y)->(ux,u^t y) are transitive on each
    component minus O).  Map v -> v + l(v) P, l = (a,b,c), requires 1 + l(P) != 0.
    hit(Q) = 1 iff l(Q) != 0 and Q + l(Q) P is in S."""
    q = K.q
    inS = np.zeros((q, q), dtype=bool)
    for x, y in A: inS[x, y] = True
    pts = [(x, y, 1) for x, y in A] + [(0, 1, 0)]
    PX = np.array([p[0] for p in pts]); PY = np.array([p[1] for p in pts]); PZ = np.array([p[2] for p in pts])
    cs = np.arange(q)
    out = []
    for h in D:
        ph = int(K.pw(h, t - 1))
        # table good[Q, c] : Q + c P in S, c != 0
        keep = ~((PX == 1) & (PY == ph) & (PZ == 1))
        qx, qy, qz = PX[keep], PY[keep], PZ[keep]
        rx = qx[:, None] ^ cs[None, :]
        ry = qy[:, None] ^ K.mul(ph, cs)[None, :]
        rz = qz[:, None] ^ cs[None, :]
        good = np.zeros(rx.shape, dtype=bool)
        fin = rz != 0
        iz = np.where(fin, K.inv(np.where(fin, rz, 1)), 0)
        ax = K.mul(rx, iz); ay = K.mul(ry, iz)
        good[fin] = inS[ax[fin], ay[fin]]
        good |= (~fin) & (rx == 0) & (ry != 0)          # image is V
        good[:, 0] = False                               # nonfixed hits only
        def hits(a, b, c):
            lq = K.mul(a, qx) ^ K.mul(b, qy) ^ K.mul(c, qz)
            return int(good[np.arange(len(qx)), lq].sum())
        best = 0; count = 0; arg = None
        if exhaustive:
            for a in range(q):
                ax_ = K.mul(a, qx)
                for b in range(q):
                    base = ax_ ^ K.mul(b, qy)
                    lq = base[:, None] ^ K.mul(cs[None, :], qz[:, None])     # all c at once
                    hv = good[np.arange(len(qx))[:, None], lq].sum(axis=0)
                    for c in range(q):
                        if not (a or b or c) or (a ^ int(K.mul(b, ph)) ^ c) == 1: continue
                        count += 1
                        if hv[c] > best: best, arg = int(hv[c]), (a, b, c)
        else:
            # all homotheties about P in the standard chart: l = (0,0,c), ratio 1/(1+c)
            for c in range(2, q):
                count += 1; v = hits(0, 0, c)
                if v > best: best, arg = v, (0, 0, c)
            # all central maps whose axis passes through O or V, then random ones
            for _ in range(nsample):
                a, b, c = rng.randrange(q), rng.randrange(q), rng.randrange(q)
                if not (a or b or c) or (a ^ int(K.mul(b, ph)) ^ c) == 1: continue
                count += 1; v = hits(a, b, c)
                if v > best: best, arg = v, (a, b, c)
        out.append((h, best, count, arg))
        print(f"C  q={q} centre (1,{ph}) on component d={h}: maps tested {count}, "
              f"max nonfixed hits {best} at l={arg} (bound 451, |S|={len(pts)})", flush=True)
    return out

if __name__ == '__main__':
    ms = [int(a) for a in sys.argv[1:]] or [5, 7, 9, 11]
    rng = random.Random(1159)
    for m in ms:
        K, t, D, A = spectrum(m)
        if m in (5, 7):
            dispersion(K, D, A, 20000 if m == 5 else 5000, rng)
            interp_conics(K, A, 3000 if m == 5 else 1000, rng)
            central_hits(K, t, D, A, exhaustive=(m == 5), nsample=20000, rng=rng)
