"""Core helpers (prime p): points of PG(2,p), line loads, degree-d monomials, the action of a
projectivity on degree-d forms, eigenspaces, the collineation stabiliser of a point set
(frame method), and a wrapper around the C accumulator hyperacc."""
import itertools, os, subprocess, math
import numpy as np
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
BUILD = os.environ.get('W49_BUILD', os.path.join(HERE, 'build'))
HA = os.path.join(BUILD, 'hyperacc')


def build():
    os.makedirs(BUILD, exist_ok=True)
    if not os.path.exists(HA) or os.path.getmtime(HA) < os.path.getmtime(os.path.join(HERE, 'hyperacc.c')):
        subprocess.check_call(['gcc', '-O2', '-o', HA, os.path.join(HERE, 'hyperacc.c')])


# ---------- points ----------
def all_points(p):
    P = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
    return np.array(P, dtype=np.int64)


_INV = {}


def _invtab(p):
    if p not in _INV:
        t = np.zeros(p, dtype=np.int64)
        for a in range(1, p): t[a] = pow(a, p - 2, p)
        _INV[p] = t
    return _INV[p]


def norm(V, p):
    """Normalise rows so that the first nonzero coordinate is 1 (vectorised)."""
    V = np.atleast_2d(np.asarray(V, dtype=np.int64) % p)
    nz = V != 0
    first = np.argmax(nz, axis=1)
    lead = V[np.arange(len(V)), first]
    return V * _invtab(p)[lead][:, None] % p


def index_of(V, p):
    V = norm(V, p)
    idx = np.empty(len(V), dtype=np.int64)
    a = V[:, 0] == 1
    idx[a] = V[a, 1] * p + V[a, 2]
    b = (V[:, 0] == 0) & (V[:, 1] == 1)
    idx[b] = p * p + V[b, 2]
    c = (V[:, 0] == 0) & (V[:, 1] == 0)
    idx[c] = p * p + p
    return idx


def read_set(path, p):
    pts = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'):
            continue
        pts.append([int(x) for x in ln.split()[:3]])
    S = norm(np.array(pts), p)
    _, u = np.unique(index_of(S, p), return_index=True)
    return S[np.sort(u)]


def loads(S, p, P=None):
    if P is None:
        P = all_points(p)
    L = np.zeros(len(P), dtype=np.int64)
    for i in range(0, len(S), 64):
        L += ((P @ S[i:i + 64].T) % p == 0).sum(1)
    return L


# ---------- forms ----------
def monomials(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def eval_monos(X, p, d):
    X = np.asarray(X, dtype=np.int64) % p
    cols = []
    for (a, b, c) in monomials(d):
        v = np.ones(len(X), dtype=np.int64)
        for _ in range(a): v = v * X[:, 0] % p
        for _ in range(b): v = v * X[:, 1] % p
        for _ in range(c): v = v * X[:, 2] % p
        cols.append(v)
    return np.stack(cols, 1)


def polymul(f, g, p):
    h = {}
    for e1, c1 in f.items():
        for e2, c2 in g.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2])
            h[e] = (h.get(e, 0) + c1 * c2) % p
    return h


def form_action(M, p, d):
    """Matrix T (N x N) with (F o M) = T @ F in the monomial basis (F as coefficient column)."""
    mons = monomials(d); ix = {m: i for i, m in enumerate(mons)}
    lin = [{(1, 0, 0): int(M[i, 0]) % p, (0, 1, 0): int(M[i, 1]) % p, (0, 0, 1): int(M[i, 2]) % p} for i in range(3)]
    T = np.zeros((len(mons), len(mons)), dtype=np.int64)
    for j, (a, b, c) in enumerate(mons):
        f = {(0, 0, 0): 1}
        for _ in range(a): f = polymul(f, lin[0], p)
        for _ in range(b): f = polymul(f, lin[1], p)
        for _ in range(c): f = polymul(f, lin[2], p)
        for e, v in f.items():
            if v:
                T[ix[e], j] = (T[ix[e], j] + v) % p
    return T


def nullspace(A, p):
    A = np.array(A, dtype=np.int64) % p
    r, c = A.shape
    A = A.copy(); piv = []; row = 0
    for col in range(c):
        if row == r: break
        nzr = np.nonzero(A[row:, col])[0]
        if len(nzr) == 0: continue
        k = row + nzr[0]
        A[[row, k]] = A[[k, row]]
        A[row] = A[row] * pow(int(A[row, col]), p - 2, p) % p
        for i in range(r):
            if i != row and A[i, col]:
                A[i] = (A[i] - A[i, col] * A[row]) % p
        piv.append(col); row += 1
    free = [j for j in range(c) if j not in piv]
    B = []
    for f in free:
        v = np.zeros(c, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-A[i, f]) % p
        B.append(v)
    return np.array(B, dtype=np.int64).reshape(len(B), c)


def eigenspaces(M, p, d):
    """All F_p-rational eigenspaces of F -> F o M on degree-d forms (semi-invariant curves)."""
    T = form_action(M, p, d)
    N = T.shape[0]; out = []
    for lam in range(1, p):
        B = nullspace((T - lam * np.eye(N, dtype=np.int64)) % p, p)
        if len(B):
            out.append((lam, B))
    return out


# ---------- group ----------
def det3(A, p):
    A = np.asarray(A, dtype=np.int64)
    return int(round(np.linalg.det(A.astype(float)))) % p if False else int(
        (A[0, 0] * (A[1, 1] * A[2, 2] - A[1, 2] * A[2, 1]) - A[0, 1] * (A[1, 0] * A[2, 2] - A[1, 2] * A[2, 0])
         + A[0, 2] * (A[1, 0] * A[2, 1] - A[1, 1] * A[2, 0])) % p)


def matinv(A, p):
    A = np.asarray(A, dtype=np.int64) % p
    aug = np.concatenate([A, np.eye(3, dtype=np.int64)], 1)
    for col in range(3):
        k = col + int(np.nonzero(aug[col:, col])[0][0])
        aug[[col, k]] = aug[[k, col]]
        aug[col] = aug[col] * pow(int(aug[col, col]), p - 2, p) % p
        for i in range(3):
            if i != col and aug[i, col]:
                aug[i] = (aug[i] - aug[i, col] * aug[col]) % p
    return aug[:, 3:]


def frame_map(F4, p):
    """Matrix sending e1,e2,e3,(1,1,1) to the 4 columns-points F4 (rows)."""
    A = np.asarray(F4[:3], dtype=np.int64).T % p
    lam = matinv(A, p) @ np.asarray(F4[3], dtype=np.int64) % p
    if np.any(lam == 0):
        return None
    return A * lam[None, :] % p


def solve_proj(src, dst, p):
    a = frame_map(src, p); b = frame_map(dst, p)
    if a is None or b is None: return None
    return b @ matinv(a, p) % p


def proj_key(M, p):
    M = np.asarray(M, dtype=np.int64) % p
    f = M.flatten()
    k = int(np.nonzero(f)[0][0])
    return tuple((f * pow(int(f[k]), p - 2, p) % p).tolist())


def stabiliser(S, p):
    """Full collineation stabiliser (PGammaL = PGL for prime p). Complete frame method:
    point classes by the histogram of loads of the p+1 lines through the point; a frame of 4 points
    of S in general position (rarest classes first); image frames must match classes and the loads
    of the 6 joining lines (pair-load matrix, vectorised); every candidate projectivity is tested on S."""
    P = all_points(p); L = loads(S, p, P)
    n = len(S)
    Sidx = set(index_of(S, p).tolist())
    inv = []
    for x in S:
        on = np.nonzero((P @ x) % p == 0)[0]
        inv.append(tuple(np.bincount(L[on], minlength=p + 2).tolist()))
    classes = {}
    for i, k in enumerate(inv): classes.setdefault(k, []).append(i)
    # pair-load matrix
    LL = np.zeros((n, n), dtype=np.int64)
    for i in range(n - 1):
        ln = np.cross(S[i][None, :], S[i + 1:]) % p
        v = L[index_of(ln, p)]
        LL[i, i + 1:] = v; LL[i + 1:, i] = v
    order = sorted(range(n), key=lambda i: (len(classes[inv[i]]), i))
    fr = []
    for i in order:
        cand = fr + [i]
        if len(cand) == 3 and det3(S[cand].T, p) == 0: continue
        if len(cand) == 4 and not all(det3(S[list(c)].T, p) for c in itertools.combinations(cand, 3)): continue
        fr = cand
        if len(fr) == 4: break
    cl = [np.array(classes[inv[fr[k]]]) for k in range(4)]
    G = []
    def rec(img):
        k = len(img)
        if k == 4:
            M = solve_proj(S[fr], S[img], p)
            if M is None: return
            im = index_of(S @ M.T % p, p)
            if all(int(x) in Sidx for x in im): G.append(M)
            return
        c = cl[k]
        ok = np.ones(len(c), dtype=bool)
        for a in range(k):
            ok &= LL[img[a], c] == LL[fr[a], fr[k]]
            ok &= c != img[a]
        for j in c[ok].tolist():
            if k == 2 and det3(S[[img[0], img[1], j]].T, p) == 0: continue
            if k == 3 and not all(det3(S[list(t)].T, p) for t in itertools.combinations(img + [j], 3)): continue
            rec(img + [j])
    rec([])
    return G, classes


def element_order(M, p):
    I = proj_key(np.eye(3, dtype=np.int64), p); A = M.copy()
    for k in range(1, 10 * p * p):
        if proj_key(A, p) == I: return k
        A = A @ M % p
    return -1


def prime_order_classes(G, p):
    """One representative per G-conjugacy class of elements of prime order."""
    keys = [proj_key(M, p) for M in G]
    invs = [matinv(M, p) for M in G]
    seen = set(); reps = []
    for M, k in zip(G, keys):
        if k in seen: continue
        o = element_order(M, p)
        cls = set(proj_key(B @ M @ Bi % p, p) for B, Bi in zip(G, invs))
        seen |= cls
        if o > 1 and all(o % q for q in range(2, int(math.isqrt(o)) + 1)):
            reps.append((M, o, len(cls)))
    return reps


def orbits(S, M, p):
    """Orbits of <M> on S (list of index lists)."""
    idx = index_of(S, p); pos = {int(v): i for i, v in enumerate(idx)}
    img = [pos[int(v)] for v in index_of(S @ M.T % p, p)]
    seen = [False] * len(S); out = []
    for i in range(len(S)):
        if seen[i]: continue
        o = []; j = i
        while not seen[j]:
            seen[j] = True; o.append(j); j = img[j]
        out.append(o)
    return out


# ---------- accumulator ----------
def run_hyperacc(p, conds, weights, mode, T=0, seed=1, tau=1, lc=None):
    """All curves with count >= tau (deduplicated). With lc = (deg, B, S): the C side computes
    m* (points of S on the curve minus those on F_p-line components) and keeps m* >= tau;
    returns (m*, raw, y). Without lc returns (count, count, y)."""
    d = conds.shape[1]
    inp = ['%d %d %d %d %d %d %d' % (p, d, len(conds), mode, T, seed, tau)]
    for w, c in zip(weights, conds):
        inp.append('%d ' % w + ' '.join(str(int(x)) for x in c))
    if lc is None:
        inp.append('0')
    else:
        deg, B, S = lc
        mons = monomials(deg)
        inp.append('1 %d %d' % (deg, len(mons)))
        inp += ['%d %d %d' % m for m in mons]
        inp += [' '.join(str(int(x)) for x in row) for row in B]
        inp.append('%d' % len(S))
        inp += ['%d %d %d' % tuple(int(x) for x in v) for v in S]
    r = subprocess.run([HA], input='\n'.join(inp) + '\n', capture_output=True, text=True, check=True)
    best = {}; info = {}
    inv = _invtab(p)
    for ln in r.stdout.split('\n'):
        if ln.startswith('#'):
            t = ln[1:].split(); info[t[0]] = int(t[1]); continue
        if ln.strip():
            v = [int(x) for x in ln.split()]
            if lc is None: m, raw, y = v[0], v[0], v[1:]
            else: m, raw, y = v[0], v[1], v[2:]
            k = next(i for i, x in enumerate(y) if x)
            s_ = int(inv[y[k]]); key = tuple(x * s_ % p for x in y)
            if key not in best or best[key][0] < m: best[key] = (m, raw)
    top = sorted(((mr[0], mr[1], np.array(k, dtype=np.int64)) for k, mr in best.items()), key=lambda t: (-t[0], -t[1]))
    return top, info


def detect_k95(n, j, T, conf=0.95):
    """Smallest k (conditions on the curve, out of n) found with prob >= conf by T random j-nets."""
    for k in range(j, n + 1):
        q = math.comb(k, j) / math.comb(n, j)
        if 1 - (1 - q) ** T >= conf:
            return k
    return n + 1
