"""Shared helpers for W42-cofactor-fibres (own code).

Finite fields F_q (q prime, 9, 27) by tables, PG(2,q), loading of the repo's witness sets, and pencil data of a
line l through a point V of S in line-centred coordinates:
  l = {z = 0}, V = (0,1,0), R_m = (1,m,0); affine points (a,b); the line of slope m through (a,b) has intercept
  c = b - m a.  n_m(c) = |A cap {y = mx + c}|, A = S minus l.
Polynomials are coefficient lists [1, c_1, ..., c_D] (c_i = coefficient of X^{D-i}), monic.

The GF tables and the PG point order of the wave-30 toolkit are reused only so that the index-based q = 9, 27 sets
load (relative import)."""
import os, sys, json, random

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', '..'))
REPO = os.path.normpath(os.path.join(RES, '..', '..'))
sys.path.insert(0, os.path.join(RES, '2026-12-12_wave30_closure', 'scripts'))
import pg as _pg  # noqa: E402

_PL = {}


def plane(q):
    if q not in _PL:
        _PL[q] = _pg.PG(q)
    return _PL[q]


class Field:
    def __init__(self, q):
        F = plane(q).F
        self.q, self.p = q, F.p
        self.A = [[int(x) for x in row] for row in F.add]
        self.M = [[int(x) for x in row] for row in F.mul]
        self.N = [int(x) for x in F.neg]
        self.I = [int(x) for x in F.inv]
        self.S = [[self.A[a][self.N[b]] for b in range(q)] for a in range(q)]
        # self-test of the field axioms on a sample
        for a in range(q):
            assert self.A[a][0] == a and self.M[a][1] == a
            if a:
                assert self.M[a][self.I[a]] == 1

    def of_int(self, n):
        """n * 1 in F_q (prime subfield elements are encoded 0..p-1)."""
        return n % self.p

    def pw(self, a, j):
        r = 1
        for _ in range(j):
            r = self.M[r][a]
        return r


def pmul(F, P, Q):
    out = [0] * (len(P) + len(Q) - 1)
    for i, x in enumerate(P):
        if x:
            Mx = F.M[x]
            for j, y in enumerate(Q):
                if y:
                    out[i + j] = F.A[out[i + j]][Mx[y]]
    return out


def from_roots(F, roots):
    c = [1]
    for r in roots:
        c = pmul(F, c, [1, F.N[r]])
    return c


def ppow(F, P, k):
    out = [1]
    for _ in range(k):
        out = pmul(F, out, P)
    return out


def all_monic(F, u):
    """all monic polynomials of degree u over F_q (coefficient lists)."""
    if u == 0:
        return [[1]]
    out = []
    def rec(pref):
        if len(pref) == u + 1:
            out.append(list(pref)); return
        for a in range(F.q):
            pref.append(a); rec(pref); pref.pop()
    rec([1])
    return out


def load_coords(path, q):
    return _pg.read_coords(path, plane(q))


def load_index_set(path, i):
    return sorted(json.load(open(path))[i])


def _inv3(F, Mt):
    A = [list(r) + [int(i == j) for j in range(3)] for i, r in enumerate(Mt)]
    for c in range(3):
        piv = next(r for r in range(c, 3) if A[r][c])
        A[c], A[piv] = A[piv], A[c]
        iv = F.I[A[c][c]]; A[c] = [F.M[iv][x] for x in A[c]]
        for r in range(3):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [F.S[x][F.M[f][y]] for x, y in zip(A[r], A[c])]
    return [r[3:] for r in A]


def _mv(F, Mt, v):
    out = []
    for r in Mt:
        a = 0
        for x, y in zip(r, v):
            a = F.A[a][F.M[x][y]]
        out.append(a)
    return out


def lines_of(q):
    G = plane(q)
    return [list(map(int, G.Lpts[l])) for l in range(G.N)]


def pencil(q, S, l, V, C, rng=None):
    """pencil data of line l (index), V in S cap l.  rng: optional random frame (R0, O random)."""
    G = plane(q); F = Field(q)
    pts = [int(x) for x in G.Lpts[l]]
    cand = [x for x in pts if x != V]
    R0 = rng.choice(cand) if rng else cand[0]
    offl = [x for x in range(G.N) if not G.I[l, x]]
    O = rng.choice(offl) if rng else offl[0]
    Mt = [[int(G.P[R0][i]), int(G.P[V][i]), int(G.P[O][i])] for i in range(3)]
    Mi = _inv3(F, Mt)
    A, Sd, w = [], set(), 0
    for P in S:
        x, y, z = _mv(F, Mi, [int(t) for t in G.P[P]])
        if z == 0:
            w += 1
            if x:
                Sd.add(F.M[y][F.I[x]])
        else:
            iz = F.I[z]; A.append((F.M[x][iz], F.M[y][iz]))
    dirs = []
    for m in range(q):
        if m in Sd:
            continue
        n = [0] * q
        for a, b in A:
            n[F.S[b][F.M[m][a]]] += 1
        dirs.append(dict(m=m, n=n, clean=(min(n) >= 1 and max(n) <= C)))
    return dict(F=F, A=A, w=w, e=len(A) - q, dirs=dirs, k=C - 1, C=C, q=q)


def defect_data(P, d):
    """for a clean direction dict d: eps profile, E_m, F_m, d_m, f_m, rho_m, sigma_m (k = C-1)."""
    F, k, C = P['F'], P['k'], P['C']
    roots, Fm = [], []
    rho = 0
    for c, n in enumerate(d['n']):
        eps = (n - 1) % k
        roots += [c] * eps
        if n == C:
            Fm.append(c)
        mu = ((n - 1) + (k - 1) * eps) // k
        rho += max(mu - 1, 0)
    sig = sum(1 for n in d['n'] if n >= 2)
    return dict(E=from_roots(F, roots), Eroots=roots, Fm=Fm, dm=len(roots), fm=len(Fm), rho=rho, sigma=sig)


def witnesses():
    """(label, q, S, C) for the witness sets used in W40 plus the char-3 controls."""
    R = os.path.join(REPO, 'results')
    W32 = os.path.join(RES, '2026-12-12_wave32_target_cap4', 'data')
    W30 = os.path.join(RES, '2026-12-12_wave30_closure', 'data')
    W40 = os.path.join(RES, '2026-12-12_wave40_defect_ilp', 'data')
    out = [('q7_cap4', 7, load_coords(os.path.join(R, 'q7_cap4.txt'), 7), 4)]
    for f in ['q7_cap4_k5_s16.txt', 'q7_cap4_k5_s17.txt', 'q7_cap4_k6_s19.txt', 'q7_cap4_k6_s20.txt']:
        out.append((f[:-4], 7, load_coords(os.path.join(W32, f), 7), 4))
    out.append(('q11_cap4_Klein', 11, load_coords(os.path.join(R, 'q11_cap4.txt'), 11), 4))
    for f in ['arc28_4external.txt', 'set29_one_8secant.txt']:
        out.append(('q13nm_' + f[:-4], 13, load_coords(os.path.join(R, 'q13_nearmiss', f), 13), 4))
    out.append(('q13_cap5', 13, load_coords(os.path.join(R, 'q13_cap5.txt'), 13), 5))
    out.append(('q17_nm_s36_seed1', 17, load_coords(os.path.join(W40, 'nearmiss_p17_s36_seed1.txt'), 17), 4))
    out.append(('q17_cap5', 17, load_coords(os.path.join(R, 'q17_cap5.txt'), 17), 5))
    out.append(('q19_cap5', 19, load_coords(os.path.join(R, 'q19_cap5.txt'), 19), 5))
    out.append(('q19_nm_s41_seed1', 19, load_coords(os.path.join(W40, 'nearmiss_p19_s41_seed1.txt'), 19), 4))
    for i in (0, 6, 10, 20):
        out.append((f'q9_set{i}', 9, load_index_set(os.path.join(W30, 'sets_q9.json'), i), 4))
    out.append(('q27_54set', 27, load_index_set(os.path.join(W30, 'sets_q27.json'), 0), 4))
    return out


def line_reps(q, S):
    """all (l, V) pairs with V the first point of S on l (one V per line meeting S)."""
    G = plane(q); Ss = set(S); out = []
    for l in range(G.N):
        on = [int(x) for x in G.Lpts[l] if int(x) in Ss]
        if on:
            out.append((l, on[0], len(on)))
    return out
