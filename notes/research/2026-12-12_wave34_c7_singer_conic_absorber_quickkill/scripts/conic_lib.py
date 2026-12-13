"""Shared tools: Singer line coordinates, conic/line classification, phi-maximisation over conics.

Convention (checked in selftest()): for a nondegenerate symmetric S (the DUAL conic, S ~ adj(Q) where Q is the point
conic x^T Q x = 0), a line with coordinate vector a is
    tangent  iff a^T S a = 0,
    secant   iff chi(-det(S) * a^T S a) = +1,
    external iff chi(-det(S) * a^T S a) = -1.
We normalise S so that chi(-det S) = +1; then 'non-external' iff chi(a^T S a) in {0, +1}.
"""
import numpy as np


def legendre_table(p):
    t = np.full(p, -1, np.int8); t[0] = 0
    t[(np.arange(1, p) ** 2) % p] = 1
    return t


def chi(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)


def matmul(A, B, p):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % p for j in range(3)] for i in range(3)]


def matpow(A, e, p):
    R = [[int(i == j) for j in range(3)] for i in range(3)]
    while e:
        if e & 1: R = matmul(R, A, p)
        A = matmul(A, A, p); e >>= 1
    return R


def det3(S, p):
    return (S[0][0] * (S[1][1] * S[2][2] - S[1][2] * S[2][1]) - S[0][1] * (S[1][0] * S[2][2] - S[1][2] * S[2][0])
            + S[0][2] * (S[1][0] * S[2][1] - S[1][1] * S[2][0])) % p


def adj3(S, p):
    c = lambda i, j: (S[(i + 1) % 3][(j + 1) % 3] * S[(i + 2) % 3][(j + 2) % 3]
                      - S[(i + 1) % 3][(j + 2) % 3] * S[(i + 2) % 3][(j + 1) % 3])
    return [[c(j, i) % p for j in range(3)] for i in range(3)]


def singer_lines(p, abc, residues, m):
    """coordinate vectors (rows) of all lines j = c + m k (k = 0..N/m-1), c in residues; line j = D + j."""
    a, b, c = abc
    M = [[0, 0, a], [1, 0, b], [0, 1, c]]
    N = p * p + p + 1
    Minv = matpow(M, N * (p - 1) - 1, p)          # x has order dividing N (p-1)
    assert matmul(M, Minv, p) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    step = np.array(matpow(Minv, m, p), dtype=np.int64)
    d = N // m; out = []
    for c0 in residues:
        r = np.array(matpow(Minv, c0, p)[2], dtype=np.int64)   # e2^T M^{-c0}
        for k in range(d):
            out.append(r.copy()); r = (r @ step) % p
    return np.array(out, dtype=np.int64)


def singer_points(p, abc, idx):
    a, b, c = abc
    M = np.array([[0, 0, a], [1, 0, b], [0, 1, c]], dtype=np.int64)
    out = []; v = np.array([1, 0, 0], dtype=np.int64); cur = 0
    for i in sorted(idx):
        while cur < i: v = (M @ v) % p; cur += 1
        out.append(v.copy())
    return np.array(out)


def features(A, p):
    """n x 6 float matrix (a0^2, a1^2, a2^2, 2a0a1, 2a0a2, 2a1a2) mod p; a^T S a = F @ s, s = (S00,S11,S22,S01,S02,S12)."""
    a0, a1, a2 = A[:, 0], A[:, 1], A[:, 2]
    F = np.stack([a0 * a0, a1 * a1, a2 * a2, 2 * a0 * a1, 2 * a0 * a2, 2 * a1 * a2], 1) % p
    return F.astype(np.float64)


def s_to_S(s):
    return [[s[0], s[3], s[4]], [s[3], s[1], s[5]], [s[4], s[5], s[2]]]


def det_s(s, p):
    return det3(s_to_S([int(x) for x in s]), p)


def normalise(s, p, nsq):
    """return s scaled so that chi(-det)=+1, or None if degenerate."""
    dd = det_s(s, p)
    if dd == 0: return None
    if chi(-dd, p) == 1: return s
    return (np.asarray(s, dtype=np.int64) * nsq) % p


def score_batch(F, Sb, p, leg):
    """Sb: 6 x B (normalised). returns #non-external lines per column."""
    V = np.fmod(F @ Sb.astype(np.float64), p).astype(np.int64)
    return (leg[V] >= 0).sum(0)


def random_search(F, p, ntot, rng, batch=2000, keep=20):
    leg = legendre_table(p)
    nsq = next(x for x in range(2, p) if leg[x] == -1)
    best = []  # (score, s)
    done = 0
    while done < ntot:
        Sb = rng.integers(0, p, size=(6, batch))
        # normalisation: compute det for each column vectorised
        s0, s1, s2, s3, s4, s5 = Sb
        dt = (s0 * (s1 * s2 - s5 * s5) - s3 * (s3 * s2 - s5 * s4) + s4 * (s3 * s5 - s1 * s4)) % p
        ok = dt != 0
        flip = leg[(-dt) % p] == -1
        Sb = np.where(flip[None, :], (Sb * nsq) % p, Sb)[:, ok]
        sc = score_batch(F, Sb, p, leg)
        top = np.argsort(-sc)[:keep]
        best += [(int(sc[t]), Sb[:, t].copy()) for t in top]
        best.sort(key=lambda x: -x[0]); best = best[:keep]
        done += batch
    return best


def coord_ascent(F, s, p, rng, maxsweeps=50):
    """coordinate ascent: for each of the 6 coefficients try all p values (keeping chi(-det)=+1 by rescaling
    is not possible coordinate-wise, so we evaluate the score with the correct sign for each value)."""
    leg = legendre_table(p)
    s = np.array(s, dtype=np.int64)
    V0 = F @ s.astype(np.float64)
    cur = score_full(F, s, p, leg)
    T = np.arange(p, dtype=np.float64)
    for sweep in range(maxsweeps):
        improved = False
        for k in rng.permutation(6):
            # values for all t: V0 - s_k F_k + t F_k
            base = V0 - s[k] * F[:, k]
            Vt = np.fmod(base[:, None] + F[:, k][:, None] * T[None, :], p).astype(np.int64)   # n x p
            st = np.repeat(s[:, None], p, 1); st[k] = np.arange(p)
            s0, s1, s2, s3, s4, s5 = st
            dt = (s0 * (s1 * s2 - s5 * s5) - s3 * (s3 * s2 - s5 * s4) + s4 * (s3 * s5 - s1 * s4)) % p
            e = leg[(-dt) % p].astype(np.int64)          # 0 if degenerate
            L = leg[Vt].astype(np.int64)
            sc = ((L == 0) | (L == e[None, :])).sum(0)
            sc[e == 0] = -1
            t = int(np.argmax(sc))
            if sc[t] > cur:
                cur = int(sc[t]); s[k] = t; V0 = base + t * F[:, k]; improved = True
        if not improved: break
    return cur, s


def score_full(F, s, p, leg):
    dd = det_s(s, p)
    if dd == 0: return -1
    e = leg[(-dd) % p]
    L = leg[np.fmod(F @ np.asarray(s, np.float64), p).astype(np.int64)]
    return int(((L == 0) | (L == e)).sum())


def selftest(p=13, trials=30, seed=1):
    """brute-force check of the classification convention on random conics and all lines."""
    rng = np.random.default_rng(seed)
    pts = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
    P = np.array(pts, dtype=np.int64)
    lines = P.copy()
    leg = legendre_table(p)
    nbad = 0; nt = 0
    while nt < trials:
        s = rng.integers(0, p, 6)
        if det_s(s, p) == 0: continue
        nt += 1
        S = s_to_S([int(x) for x in s]); Q = np.array(adj3(S, p), dtype=np.int64)
        onC = ((P @ Q) * P).sum(1) % p == 0
        assert onC.sum() == p + 1
        inc = (lines @ P.T) % p == 0
        cnt = (inc & onC[None, :]).sum(1)
        dd = det_s(s, p)
        v = ((lines @ np.array(S)) * lines).sum(1) % p
        cls = np.array([leg[(-dd * x) % p] for x in v])
        pred = np.where(v == 0, 1, np.where(cls == 1, 2, 0))
        nbad += int((pred != cnt).sum())
    return nbad
