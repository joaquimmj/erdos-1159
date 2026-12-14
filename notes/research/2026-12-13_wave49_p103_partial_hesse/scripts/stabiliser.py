"""Full collineation stabiliser of a point set S in PG(2,p), p prime (PGammaL = PGL).
Method: point invariants (histogram of loads of the p+1 lines through x), choose a frame
(4 points of S in general position, from the rarest classes), enumerate image frames with
matching invariants and matching loads of the 6 joining lines, test each projectivity on S.
Complete: every collineation fixing S maps the frame to such an image frame."""
import sys, itertools, numpy as np
from pg import *


def point_invariants(S, p, P, L):
    inv = []
    for x in S:
        on = np.nonzero((P @ x) % p == 0)[0]          # lines through x (dual coords)
        h = np.bincount(L[on], minlength=p + 2)
        inv.append(tuple(h.tolist()))
    return inv


def line_through(a, b, p):
    return np.cross(a, b) % p


def stabiliser(S, p, verbose=True):
    P = all_points(p)
    L = loads(S, p, P)
    Sidx = set(index_of(S, p).tolist())
    inv = point_invariants(S, p, P, L)
    classes = {}
    for i, k in enumerate(inv):
        classes.setdefault(k, []).append(i)
    cls_sizes = sorted(len(v) for v in classes.values())
    if verbose:
        print('point-invariant classes on S:', len(classes), 'sizes', cls_sizes)
    lid = lambda a, b: int(index_of(line_through(S[a], S[b], p)[None, :], p)[0])
    order = sorted(range(len(S)), key=lambda i: len(classes[inv[i]]))
    # frame: greedy from rare classes, general position
    fr = []
    for i in order:
        cand = fr + [i]
        if len(cand) >= 3 and det3(S[cand[:3]].T, p) == 0:
            continue
        if len(cand) == 4:
            ok = all(det3(S[list(c)].T, p) != 0 for c in itertools.combinations(cand, 3))
            if not ok:
                continue
        fr = cand
        if len(fr) == 4:
            break
    if verbose:
        print('frame class sizes', [len(classes[inv[i]]) for i in fr])
    pairs = list(itertools.combinations(range(4), 2))
    want = {(a, b): L[lid(fr[a], fr[b])] for a, b in pairs}
    G = []
    def rec(img):
        k = len(img)
        if k == 4:
            M = solve_proj(S[fr], S[img], p)
            if M is None:
                return
            im = index_of(S @ M.T % p, p)
            if all(int(x) in Sidx for x in im):
                G.append(M)
            return
        for j in classes[inv[fr[k]]]:
            if j in img:
                continue
            if any(L[lid(img[a], j)] != want[(a, k)] for a in range(k)):
                continue
            if k == 2 and det3(S[[img[0], img[1], j]].T, p) == 0:
                continue
            rec(img + [j])
    rec([])
    return G, P, L


def element_order(M, p):
    I = proj_key(np.eye(3, dtype=np.int64), p)
    A = M.copy()
    for k in range(1, 5000):
        if proj_key(A, p) == I:
            return k
        A = A @ M % p
    return -1


if __name__ == '__main__':
    p = int(sys.argv[1]); S = read_set(sys.argv[2])
    G, P, L = stabiliser(S, p)
    from collections import Counter
    print('|Stab| =', len(G), 'element orders', sorted(Counter(element_order(M, p) for M in G).items()))
