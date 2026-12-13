"""|Aut(S)| in PGammaL(3,9) for the wave-42 q = 9 type witnesses (read-only import of the wave-42 pg.py,
whose GF(9) encoding the witness coordinates use)."""
import sys, json, itertools
from pathlib import Path
W42 = Path(__file__).resolve().parents[2] / '2026-12-13_wave42_szonyi_weiner_defect'
sys.path.insert(0, str(W42 / 'scripts'))
import pg

P = pg.PG2(9); F = P.F if hasattr(P, 'F') else pg.GF(9)
M = lambda a, b: int(F.mul[a][b]); A = lambda a, b: int(F.add[a][b]); NEG = lambda a: int(F.neg[a]); INV = lambda a: int(F.inv[a])


def det3(m):
    t = 0
    for (i, j, k), sg in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
        x = M(M(m[0][i], m[1][j]), m[2][k])
        t = A(t, x if sg == 1 else NEG(x))
    return t


def solve3(m, b):  # Cramer
    d = det3(m)
    if d == 0: return None
    out = []
    for c in range(3):
        mc = [[(b[r] if cc == c else m[r][cc]) for cc in range(3)] for r in range(3)]
        out.append(M(det3(mc), INV(d)))
    return out


def frame_matrix(a, b, c, d):  # columns la*a, lb*b, lc*c with sum = d
    m = [[a[r], b[r], c[r]] for r in range(3)]
    lam = solve3(m, d)
    if lam is None or 0 in lam: return None
    return [[M(m[r][cc], lam[cc]) for cc in range(3)] for r in range(3)]


def matvec(m, v):
    return tuple(A(A(M(m[r][0], v[0]), M(m[r][1], v[1])), M(m[r][2], v[2])) for r in range(3))


def inv3(m):
    cols = [solve3(m, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    return [[cols[cc][r] for cc in range(3)] for r in range(3)]


def matmul(a, b):
    return [[A(A(M(a[r][0], b[0][c]), M(a[r][1], b[1][c])), M(a[r][2], b[2][c])) for c in range(3)] for r in range(3)]


def aut_order(S):
    pts = [tuple(int(x) for x in P.pts[i]) for i in S]; Sset = set(P.index(p) for p in pts)
    # a source frame inside S
    src = None
    for t in itertools.combinations(pts, 4):
        if frame_matrix(*t) is not None and all(det3([[u[r] for u in tr] for r in range(3)]) for tr in itertools.combinations(t, 3)):
            src = t; break
    Fs = inv3(frame_matrix(*src))
    frob = lambda v: tuple(M(x, x) if False else int(F.mul[x][F.mul[x][x]]) for x in v)  # x -> x^3
    cnt = 0
    for img in itertools.permutations(pts, 4):
        Mi = frame_matrix(*img)
        if Mi is None: continue
        T = matmul(Mi, Fs)
        for fr in (0, 1):
            ok = True
            for p in pts:
                v = frob(p) if fr else p
                # frobenius applied to source coordinates: need T' mapping frob(src) frame; handle by composing
                if P.index(matvec(T, v)) not in Sset: ok = False; break
            if ok: cnt += 1
    return cnt   # counts maps x -> T x and x -> T x^3 with T fixed by the frame (each group element counted once per fr)


if __name__ == '__main__':
    for d in map(json.loads, open(W42 / 'data' / 'deepen_types.jsonl')):
        if d['q'] != 9 or d['status'] != 'OPTIMAL': continue
        S = [P.index(tuple(p)) for p in d['points']]
        print(d['type'], d['s'], 'loads', sorted(set(int(x) for x in P.loads(S))), '|Aut| (PGL part, Frobenius-twisted part):', aut_order(S), flush=True)
