"""Verification of Prop O (memo section 3): move a point t of a (1..C)-set T with k_t tangents to a
bijective centre O of a cubic E and delete it.
  p = 2 mod 3: E = Fermat cubic x^3+y^3+z^3 (smooth), O = (0:0:1); every line through O meets
               E(F_p) in exactly one point.
  p = 1 mod 3: E = cuspidal cubic y z^2 = x^3 minus its cusp O = (0:1:0); every line through O except
               the cuspidal tangent z = 0 meets the smooth part in exactly one point (singular-cubic
               variant, not part of the smooth lemma).
Checks: S' = (gT minus O) u E is a (1..C+3)-set, the number of essential E-points is >= k_t (each with
exactly one tangent), and after pruning S' to a minimal set the count is kept.
Then (p = 2 mod 3 only) the greedy pruning of union_prune.py is run on top of the Prop O deletion.
Usage: python3 prop_o.py > ../out/prop_o.txt"""
import random
import sys

from pgs import *

rng = random.Random(5353)


def mat_inv_mod(B, p):
    B = [list(map(int, r)) for r in B]
    M = [B[i] + [int(i == j) for j in range(3)] for i in range(3)]
    for c in range(3):
        r = next(i for i in range(c, 3) if M[i][c] % p)
        M[c], M[r] = M[r], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [(x * iv) % p for x in M[c]]
        for i in range(3):
            if i != c and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return np.array([r[3:] for r in M], dtype=np.int64)


def g_to(t, O, p, rng):
    """random projectivity with g t = O."""
    while True:
        w1 = [rng.randrange(p) for _ in range(3)]
        w2 = [rng.randrange(p) for _ in range(3)]
        B = np.array([w1, w2, list(t)], dtype=np.int64).T  # columns w1, w2, t
        d = int(round(np.linalg.det(B))) % p
        if d == 0:
            continue
        # B maps e1,e2,e3 -> w1,w2,t ; we want t -> O: use P_O * B^{-1} with P_O mapping e3 -> O
        Binv = mat_inv_mod(B, p)
        if O == (0, 0, 1):
            PO = np.eye(3, dtype=np.int64)
        else:  # O = (0,1,0): swap e2,e3
            PO = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=np.int64)
        return (PO @ Binv) % p


def cusp_points(p):
    return [norm_pt((x, x ** 3 % p, 1), p) for x in range(p)]  # smooth points of y z^2 = x^3 (affine z=1)


def experiment(p, T, C, name):
    pl = Plane(p)
    LT = pl.loads(T)
    k = {t: int(np.sum(LT[pl.lines_through(t)] == 1)) for t in T}
    t0 = max(T, key=lambda t: k[t])
    if p % 3 == 2:
        E, O, kind = fermat_points(p), (0, 0, 1), 'fermat'
        bad = None
    else:
        E, O, kind = cusp_points(p), (0, 1, 0), 'cusp'
        bad = pl.idx((0, 0, 1))  # line z = 0
    Es = set(E)
    for _ in range(200):
        g = g_to(t0, O, p, rng)
        gT = apply(g, T, p)
        assert gT[T.index(t0)] == O
        S = set(gT) | Es
        S.discard(O)
        S = sorted(S)
        L = pl.loads(S)
        if L.min() >= 1:
            break
    else:
        return None
    assert L.max() <= C + 3
    kE = [int(np.sum(L[pl.lines_through(e)] == 1)) for e in E]
    ess = sum(1 for x in kE if x > 0)
    # prune to minimal
    Sset = set(S)
    order = list(S)
    rng.shuffle(order)
    L2 = L.copy()
    for x in order:
        ls = pl.lines_through(x)
        if L2[ls].min() >= 2:
            L2[ls] -= 1
            Sset.discard(x)
    kE2 = [int(np.sum(L2[pl.lines_through(e)] == 1)) for e in E if e in Sset]
    ess2 = sum(1 for x in kE2 if x > 0)
    out = '%4d %d %5d %-6s k_max=%4d (%.3f p) | S\': loads %d..%d, ess E = %4d (tangents per ess. point: max %d) | minimal: |S|=%d ess E = %4d (%.3f p)' % (
        p, C, len(T), kind, k[t0], k[t0] / p, L.min(), L.max(), ess, max(kE), len(Sset), ess2, ess2 / p)
    if kind == 'fermat':
        # greedy pruning of the remaining gT points on top of the Prop O deletion
        L3 = L.copy()
        Sset = set(S)
        rest = [x for x in gT if x not in Es and x != O]
        kg = {gT[i]: k[T[i]] for i in range(len(T))}
        rng.shuffle(rest)
        rest.sort(key=lambda x: kg[x])
        for x in rest:
            ls = pl.lines_through(x)
            if L3[ls].min() >= 2:
                L3[ls] -= 1
                Sset.discard(x)
        e3 = sum(1 for e in E if np.any(L3[pl.lines_through(e)] == 1))
        out += ' | +greedy: ess E = %d (%.3f p)' % (e3, e3 / p)
    return out + '  ' + name


print('# p C |T| curve k_max | Prop O set S\' | minimal subset | Prop O + greedy pruning')
seen = set()
for line in open(os.path.join(HERE, '..', 'out', 'inventory.txt')):
    p, C, s, f = line.split()
    p, C = int(p), int(C)
    if C > 9 or p < 11:
        continue
    T = read_set(os.path.join(REPO, f), p)
    r = experiment(p, T, C, os.path.basename(f))
    if r:
        print(r)
        sys.stdout.flush()
