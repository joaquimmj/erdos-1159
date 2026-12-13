"""Group-law anatomy of the curve-rich prime witnesses (p = 103 partial Hesse, p = 73 whole
Hesse, K_r cuspidal cubics) and of the char-3 two-graph.  For A = S n E:
  |A|, |E(F_p)|, group structure, E[3]-coset structure, Schur/collinear-triple count T(A)
  against random subsets of the same size, external-line count M(A) (formula vs direct),
  essential points (points on a 1-line) of S inside A and outside A.
Usage: python3 witness_groups.py > ../out/witness_groups.txt"""
import itertools
import math
import random
import sys
from collections import Counter

import numpy as np

from pg import *

random.seed(49)
SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
KC = os.path.join(REPO, 'notes/research/2026-12-12_wave24_kcensus/witnesses')
W16 = os.path.join(REPO, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit')


def hesse(p, t):
    F = lambda x, y, z: x ** 3 + y ** 3 + z ** 3 - t * x * y * z
    G = lambda x, y, z: (3 * x * x - t * y * z, 3 * y * y - t * x * z, 3 * z * z - t * x * y)
    return Cubic(p, F, G, 'Hesse t=%d' % t)


def line_profile(A, E):
    """counts of lines by number of points of A (k = 0..3), via inclusion-exclusion and directly."""
    p = E.p
    Aset = set(A)
    n2 = n3 = 0
    seen = set()
    for a, b in itertools.combinations(A, 2):
        l = cross(a, b, p)
        if l in seen:
            continue
        seen.add(l)
        k = sum(1 for x in E.on_line(l) if x in Aset)
        if k == 2:
            n2 += 1
        elif k == 3:
            n3 += 1
    a = len(A)
    N = p * p + p + 1
    n_ge1 = a * (p + 1) - math.comb(a, 2) + n3   # inclusion-exclusion, loads <= 3
    return dict(T=n3, two=n2, meet=n_ge1, external=N - n_ge1)


def rand_T(E, a, reps):
    vals = []
    for _ in range(reps):
        A = random.sample(E.smooth, a)
        vals.append(line_profile(A, E)['T'])
    return sum(vals) / reps, min(vals), max(vals)


def analyse(label, S, E, p, O, C):
    out = []
    Sset = set(S)
    A = [x for x in E.smooth if x in Sset]
    n = len(E.smooth)
    out.append('== %s : p=%d |S|=%d C=%d  E=%s |E_smooth(F_p)|=%d |sing|=%d |A|=%d (%.3f p, %.3f |E|)' % (
        label, p, len(S), C, E.name, n, len(E.sing), len(A), len(A) / p, len(A) / n))
    add = E.group(O)
    o = E.idx[O]
    order = group_structure(add, o)
    oc = Counter(order)
    out.append('  element orders: %s' % dict(sorted(oc.items())))
    # 3-torsion and coset structure
    E3 = [i for i in range(n) if order[i] in (1, 3)]
    Aidx = [E.idx[x] for x in A]
    Ai = set(Aidx)
    cos = {}
    for i in range(n):
        key = min(add[i, j] for j in E3)
        cos.setdefault(key, set()).add(i)
    fill = Counter(len(Ai & c) for c in cos.values())
    out.append('  |E[3]|=%d, #cosets=%d, A-fill of E[3]-cosets (fill:count)=%s' % (len(E3), len(cos), dict(sorted(fill.items()))))
    # largest proportion in a coset of each cyclic subgroup <g>
    best = []
    for g in range(n):
        H = {o}
        x = g
        while x != o:
            H.add(x)
            x = add[x, g]
        h = len(H)
        if h in (1, n):
            continue
        m = 0
        for c in range(n):
            m = max(m, sum(1 for y in H if add[c, y] in Ai))
        best.append((m / h, h))
    best = sorted(set(best), reverse=True)[:4]
    out.append('  best coset density among cyclic subgroups (density, |H|): %s' % best)
    # additive energy normalised
    cnt = Counter(add[i, j] for i in Aidx for j in Aidx)
    energy = sum(v * v for v in cnt.values()) / len(A) ** 3
    out.append('  additive energy E(A)/|A|^3 = %.4f  (random ~ |A|/|E| = %.4f; subgroup = 1)' % (energy, len(A) / n))
    prof = line_profile(A, E)
    rT = rand_T(E, len(A), 30)
    out.append('  T(A) (3-secants inside A) = %d ; random same size: mean %.1f [%d,%d]; pairs/3 cap = %.1f' % (
        prof['T'], rT[0], rT[1], rT[2], math.comb(len(A), 2) / 3))
    out.append('  external lines M(A) = %d  (= %.3f p^2)' % (prof['external'], prof['external'] / p ** 2))
    inc = incidence(p)
    L = loads(S, p, inc)
    out.append('  loads of S: min %d max %d' % (L.min(), L.max()))
    ess = essential(S, p, inc)
    eA = [ess[x] for x in A]
    eB = [ess[x] for x in S if x not in set(A)]
    out.append('  essential (on a 1-line): in A %d/%d (tangent lines per point: mean %.2f, min %d);'
               ' outside A %d/%d (mean %.2f, min %d)' % (
                   sum(1 for v in eA if v), len(eA), np.mean(eA), min(eA),
                   sum(1 for v in eB if v), len(eB), np.mean(eB) if eB else 0, min(eB) if eB else -1))
    # direct check of the external-line count
    P, idx, M = inc
    v = np.zeros(len(P), dtype=np.int64)
    for x in A:
        v[idx[x]] = 1
    LA = M.astype(np.int64) @ v
    out.append('  direct: lines with k points of A: %s (formula external %d)' % (dict(sorted(Counter(LA.tolist()).items())), prof['external']))
    return '\n'.join(out), A, add, order


def main():
    # p = 103 partial Hesse
    p = 103
    S = read_set(os.path.join(SW, 'p103_K7.txt'), p)
    O = norm((1, -1, 0), p)
    for t in (84, 72):
        E = hesse(p, t)
        txt, A, add, order = analyse('p103_K7 on Hesse t=%d' % t, S, E, p, O, 7)
        print(txt)
        # image of A in E/E[3] (cyclic of order 13): print as exponents of a generator of the quotient
        n = len(E.smooth)
        o = E.idx[O]
        E3 = [i for i in range(n) if order[i] in (1, 3)]
        Ai = set(E.idx[x] for x in A)
        g = next(i for i in range(n) if order[i] % 13 == 0)
        # quotient map: k*g mod E[3]
        rep = {}
        x = o
        for k in range(13):
            for j in E3:
                rep[add[x, j]] = k
            x = add[x, add[g, add[g, g]]] if False else x
            x = add[x, g] if False else x
        # simpler: walk multiples of 3g?  use g13 = order-13 element
        g13 = next(i for i in range(n) if order[i] == 13)
        rep = {}
        x = o
        for k in range(13):
            for j in E3:
                rep[add[x, j]] = k
            x = add[x, g13]
        img = Counter(rep[i] for i in Ai)
        print('  image of A in E/E[3] = Z/13 (k: points): %s' % dict(sorted(img.items())))
        ks = sorted(img)
        # multiplicative structure of the image (exclude 0): is it a coset of a subgroup of (Z/13)^*?
        nz = [k for k in ks if k]
        print('  nonzero image %s ; cubes mod 13 = %s ; quartic residues = %s' % (
            nz, sorted({pow(k, 3, 13) for k in range(1, 13)}), sorted({pow(k, 4, 13) for k in range(1, 13)})))
    # p = 73 whole Hesse member
    p = 73
    S = read_set(os.path.join(SW, 'p73_K7.txt'), p)
    E = hesse(p, 13)
    print(analyse('p73_K7 on Hesse t=13', S, E, p, norm((1, -1, 0), p), 7)[0])
    # p = 37 s93: four whole members
    p = 37
    S = read_set(os.path.join(W16, 'PG2_37_cap5_s93_1.txt'), p)
    for t in (0, 14):
        E = hesse(p, t)
        print(analyse('W16 p37 s93 on Hesse t=%d' % t, S, E, p, norm((1, -1, 0), p), 5)[0])
    # K_r p=151: cuspidal cubics y z^2 = c x^3 (and permutations)
    p = 151
    S = read_set(os.path.join(KC, 'p151_K8_kr_3.txt'), p)
    Sset = set(S)
    found = []
    for perm in itertools.permutations(range(3)):
        for c in range(1, p):
            def F(x, y, z, c=c, perm=perm):
                v = (x, y, z)
                X, Y, Z = v[perm[0]], v[perm[1]], v[perm[2]]
                return Y * Z * Z - c * X ** 3
            pts = [pt for pt in points(p) if F(*pt) % p == 0]
            k = sum(1 for pt in pts if pt in Sset)
            if k >= p - 1:
                found.append((perm, c, k, len(pts)))
    print('== K_r p151: cuspidal cubics Y Z^2 = c X^3 (coordinate permutation) with >= p-1 points of S: %s' % found)
    for perm, c, k, npts in found[:1]:
        def F(x, y, z, c=c, perm=perm):
            v = (x, y, z)
            return v[perm[1]] * v[perm[2]] ** 2 - c * v[perm[0]] ** 3

        def G(x, y, z, c=c, perm=perm):
            v = [x, y, z]
            X, Y, Z = v[perm[0]], v[perm[1]], v[perm[2]]
            g = [0, 0, 0]
            g[perm[0]] = -3 * c * X * X
            g[perm[1]] = Z * Z
            g[perm[2]] = 2 * Y * Z
            return tuple(g)
        E = Cubic(p, F, G, 'cuspidal perm=%s c=%d' % (perm, c))
        Ofl = [pt for pt in E.smooth if E.third(pt, pt) == pt]
        print(analyse('K_r p151', S, E, p, Ofl[0], 8)[0])


if __name__ == '__main__':
    main()
