"""Lemma R checks (ridge-function lemma).
(a) On AG(2,p): the space of w: F_p^2 -> F_d with constant projections in the
    directions of D has dimension 1 + k(p-1), k = p+1-|D| (d prime, d != p).
(b) For a (1..C)-set S and l_inf = z=0 after moving a chosen line there: for
    random sets K of k missing directions, does a nonzero w supported on S_aff
    with constant projections (mod d) in all other directions exist?  Lemma R
    says no whenever (p-1)^2 > k(C-1)(p-1) + (2^k-k-1)|S_aff|.
Usage: python3 ridge.py"""
import random
import numpy as np
from plane import Plane
from census import load_set
from lemma1_rank import rank_mod
from formal_root import to_affine


def proj_rows(pts, p, dirs):
    """rows: for each direction (slope m or 'v') and c=1..p-1: [line c] - [line 0]."""
    idx = {x: i for i, x in enumerate(pts)}
    rows = []
    for m in dirs:
        lab = [((b - m * a) % p) if m != 'v' else a for (a, b) in pts]
        for c in range(1, p):
            row = np.zeros(len(pts), np.int64)
            for i, l in enumerate(lab):
                if l == c:
                    row[i] += 1
                elif l == 0:
                    row[i] -= 1
            rows.append(row)
    return np.array(rows) if rows else np.zeros((0, len(pts)), np.int64)


def lemmaR_ok(p, C, k, Naff):
    return (p - 1) ** 2 > k * (C - 1) * (p - 1) + (2 ** k - k - 1) * Naff


if __name__ == '__main__':
    rnd = random.Random(1)
    alld = lambda p: list(range(p)) + ['v']
    print("(a) full-plane kernel dimensions")
    for p in [5, 7]:
        pts = [(a, b) for a in range(p) for b in range(p)]
        for d in [2, 3]:
            for k in [1, 2, 3]:
                D = rnd.sample(alld(p), p + 1 - k)
                R = proj_rows(pts, p, D)
                dim = len(pts) - rank_mod(R, d)
                print(f"  p={p} d={d} k={k}: dim={dim} predicted {1 + k*(p-1)}")
    print("(b) supported on S_aff")
    for (q, C, f) in [(11, 4, '../data/cap_q11_C4.txt'), (13, 5, '../data/cap_q13_C5.txt'),
                      (17, 5, '../data/cap_q17_C5.txt')]:
        P = Plane(q)
        S = load_set(f, P, False)
        aff, inf = to_affine(P, S, 0)
        infdirs = set()
        for y in inf:
            infdirs.add('v' if y[0] == 0 else y[1] * pow(y[0], q - 2, q) % q)
        for d in [2, 3]:
            for k in range(1, 8):
                found = 0
                trials = 30
                for t in range(trials):
                    K = set(rnd.sample(alld(q), k)) | set()
                    D = [m for m in alld(q) if m not in K]
                    # note: directions through S-points at infinity are allowed in D
                    R = proj_rows(aff, q, D)
                    if len(aff) - rank_mod(R, d) > 0:
                        found += 1
                print(f"  q={q} C={C} N_aff={len(aff)} d={d} k={k}: nonzero w found in {found}/{trials} random K;"
                      f" Lemma R excludes: {lemmaR_ok(q, C, k, len(aff))}", flush=True)
