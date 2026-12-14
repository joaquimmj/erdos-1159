"""Shared objects for the BR-7 completion-functional tests (wave 55).
Witness loading, char-3 YES sets, and the mandatory controls:
  * NT   : bare near-triangle of full pencils (pencils at V, H, O minus sides VH, HO; 3q-2 lines),
           and its primal dual (lines v, h, o minus the vertices v^h, h^o; 3q-2 points);
  * NTm  : near-triangle size-matched (random sub/superset of NT of the required size);
  * RW   : uniformly random set of the same size;
  * DM   : random set matched by degree profile (lines: histogram of point degrees d_W(P);
           points: histogram of line loads), by simulated annealing on line/point swaps.
Run everything from this scripts/ directory."""
import sys, numpy as np
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A

D32 = '../../2026-12-12_wave32_mobius_helfgott/data/'
WIT = '../../../../drafts/barriers_note/witnesses/'

def baer9(P):
    return sorted({P.index(v) for v in P.pts if all(c < 3 for c in v)})

def unital9(P):
    F = P.F
    def p4(a):
        r = 1
        for _ in range(4): r = int(F.mul[r, a])
        return r
    out = []
    for i, (a, b, c) in enumerate(P.pts):
        s = int(F.add[F.add[p4(a), p4(b)], p4(c)])
        if s == 0: out.append(i)
    return sorted(out)

def witnesses(maxq=29):
    """(q, C, name, loader) list. Prime witnesses from the repo, char-3 YES sets at q = 9, 27."""
    L = [(7, 4, 'q7_cap4', D32 + 'q7_cap4.txt'), (11, 4, 'q11_cap4_Klein', D32 + 'q11_cap4.txt'),
         (13, 5, 'q13_cap5', D32 + 'q13_cap5.txt'), (17, 5, 'q17_cap5', D32 + 'q17_cap5.txt'),
         (19, 5, 'q19_cap5', D32 + 'q19_cap5.txt'), (23, 5, 'q23_cap5', WIT + 'PG2_23_cap5_56pts.txt'),
         (29, 5, 'q29_cap5', WIT + 'PG2_29_cap5_78pts.txt'),
         (9, 4, 'S_A(9)', 'SA'), (9, 4, 'Baer(9)', 'BAER'), (9, 4, 'unital(9)', 'UNITAL'),
         (27, 4, 'S_A(27)', 'SA')]
    return [c for c in L if c[0] <= maxq]

def load(P, src):
    if src == 'SA': return S_A(P)
    if src == 'BAER': return baer9(P)
    if src == 'UNITAL': return unital9(P)
    return read_homog(P, src)

def triangle(P):
    """V=(0:0:1), H=(0:1:0), O=(1:0:0); returns indices of points and the 3 sides as point/line indices."""
    V, H, O = P.index((0, 0, 1)), P.index((0, 1, 0)), P.index((1, 0, 0))
    inc = P.inc
    def line_through(a, b):
        return int(np.where(inc[:, a] & inc[:, b])[0][0])
    return (V, H, O), (line_through(V, H), line_through(H, O), line_through(O, V))

def NT_lines(P):
    (V, H, O), (VH, HO, OV) = triangle(P)
    W = set(np.where(P.inc[:, V])[0]) | set(np.where(P.inc[:, H])[0]) | set(np.where(P.inc[:, O])[0])
    W -= {VH, HO}
    return sorted(W)

def NT_points(P):
    """Primal dual of NT: points of three non-concurrent lines minus two vertices (3q-2 points).
    Lines and points share coordinates in plane.py (inc[line, point] = dot product), so take the lines
    l_a = (1:0:0), l_b = (0:1:0), l_c = (0:0:1) and drop the vertices l_a^l_b, l_b^l_c."""
    la, lb, lc = P.index((1, 0, 0)), P.index((0, 1, 0)), P.index((0, 0, 1))
    pts = set(np.where(P.inc[la])[0]) | set(np.where(P.inc[lb])[0]) | set(np.where(P.inc[lc])[0])
    vab = int(np.where(P.inc[la] & P.inc[lb])[0][0]); vbc = int(np.where(P.inc[lb] & P.inc[lc])[0][0])
    pts -= {vab, vbc}
    return sorted(pts)

def size_matched(base, n, N, rng):
    base = list(base)
    if n <= len(base): return sorted(rng.choice(base, n, replace=False).tolist())
    rest = np.setdiff1d(np.arange(N), base)
    return sorted(base + rng.choice(rest, n - len(base), replace=False).tolist())

def hist(v, m):
    return np.bincount(v, minlength=m)[:m]

def degree_matched(P, W, rng, lines=True, iters=40000, T0=2.0):
    """Random set with the same size as W whose degree histogram matches W's (annealing on swaps).
    lines=True: W is a line set, degree = number of W-lines through each point.
    lines=False: W is a point set, degree = load of each line.  Returns (set, final L1 distance)."""
    A = P.inc.astype(np.int64)
    M = A if lines else A.T          # M[element, counted-object]: rows are elements of W
    N = P.N; n = len(W); m = P.q + 2
    x = np.zeros(N, dtype=np.int64); x[list(W)] = 1
    target = hist(M.T @ x, m)
    cur = rng.choice(N, n, replace=False)
    inset = np.zeros(N, dtype=bool); inset[cur] = True
    d = M[cur].sum(0)
    h = hist(d, m)
    dist = int(np.abs(h - target).sum())
    for it in range(iters):
        if dist == 0: break
        T = T0 * (1 - it / iters) + 1e-3
        a = rng.choice(np.where(inset)[0]); b = rng.choice(np.where(~inset)[0])
        d2 = d - M[a] + M[b]
        ch = np.where(M[a] != M[b])[0]
        h2 = h.copy()
        np.subtract.at(h2, d[ch], 1); np.add.at(h2, d2[ch], 1)
        nd = int(np.abs(h2 - target).sum())
        if nd <= dist or rng.random() < np.exp((dist - nd) / T):
            inset[a] = False; inset[b] = True; d = d2; h = h2; dist = nd
    return sorted(np.where(inset)[0].tolist()), dist
