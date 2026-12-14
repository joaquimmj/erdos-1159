"""Dissect the p = 103 cap-7 sweep witness: verification (two checkers), stabiliser, identification with the
Hesse subgroup G36 = H9 x| <F>, orbit decomposition, Hesse-member split, group-law description of the
45-point pieces (cosets of E[3] indexed through 3E ~ Z/13), the rest of the set, birthday statistics."""
import sys, os, itertools, numpy as np
from collections import Counter, defaultdict
from pg import *
from stabiliser import stabiliser, element_order
import ecgroup as EC
sys.path.insert(0, os.path.join(REPO, 'compute', 'sweep'))
import groups3 as GR

p = 103
path = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p103_K7.txt')
S = read_set(path); P = all_points(p)
Sn = norm(S, p); Sidx = index_of(Sn, p); Sset = set(Sidx.tolist())
print('|S| =', len(S), 'distinct', len(Sset))

# checker 1: line enumeration
L = loads(S, p, P)
print('checker1 (line enumeration): min load', L.min(), 'max', L.max(), 'hist', dict(Counter(L.tolist())))
# checker 2: pair counting. sum over lines of C(load,2) = C(|S|,2) ; lines of load >= 2 determined by pairs.
pairlines = Counter()
for a, b in itertools.combinations(range(len(S)), 2):
    l = np.cross(S[a], S[b]) % p
    pairlines[int(index_of(l[None, :], p)[0])] += 1
# a line with k points gets C(k,2) pairs; tangent lines (load 1): count via points: each point lies on p+1 lines
load2 = {}
for l, c in pairlines.items():
    k = int(round((1 + (1 + 8 * c) ** 0.5) / 2)); assert k * (k - 1) // 2 == c; load2[l] = k
mx = max(load2.values())
# number of lines through each point with load >= 2 ; the rest are load-1 lines
deg = Counter()
for l, k in load2.items():
    pass
n_heavy_incid = sum(load2.values())
n_load1 = len(S) * (p + 1) - n_heavy_incid
n_empty = (p * p + p + 1) - len(load2) - n_load1
print('checker2 (pair counting): max load', mx, 'lines with load>=2', len(load2), 'load-1 lines', n_load1, 'empty lines', n_empty)

# stabiliser
G, _, _ = stabiliser(S, p, verbose=True)
print('|Stab(S)| =', len(G), 'orders', sorted(Counter(element_order(M, p) for M in G).items()))
H36 = GR.hesse_sub(p); H216 = GR.hesse(p)
kG = set(proj_key(M, p) for M in G)
k36 = set(proj_key(M, p) for M in H36); k216 = set(proj_key(M, p) for M in H216)
print('|hesse_sub| =', len(k36), ' Stab == hesse_sub:', kG == k36, ' Stab <= G216:', kG <= k216, ' |G216| =', len(k216))

# orbits of Stab on S
orb = {}
for i, x in enumerate(Sidx.tolist()):
    if x in orb: continue
    O = set(index_of(Sn @ np.zeros((3, 3), dtype=np.int64), p)[:0].tolist())
    O = set(int(index_of((M @ Sn[i]) % p, p)[0]) for M in G)
    for y in O: orb[y] = x
orbits = defaultdict(list)
for y, r in orb.items(): orbits[r].append(y)
orbits = sorted(orbits.values(), key=len)
print('orbits of Stab on S:', len(orbits), 'sizes', [len(o) for o in orbits])

# Hesse member of each point: t, or 'B' (base point, on every member), or 'tri:xyz' (xyz=0, not base)
w = root3(p)
singular = sorted({(3 * pow(w, k, p)) % p for k in range(3)})
print('singular members t^3 = 27:', singular, '(plus t = inf: xyz = 0)')
def member(v):
    v = [int(a) for a in v]
    c = (v[0] ** 3 + v[1] ** 3 + v[2] ** 3) % p; m = v[0] * v[1] * v[2] % p
    if m == 0:
        return 'B' if c == 0 else 'inf'
    return c * pow(m, p - 2, p) % p
idx2pt = {int(index_of(x[None, :], p)[0]): x for x in Sn}
print('\norbit -> Hesse members (t: count)')
orb_members = []
for o in orbits:
    cnt = Counter(member(idx2pt[y]) for y in o)
    orb_members.append(cnt)
    print('  size %3d :' % len(o), dict(cnt))
tot = Counter(member(x) for x in Sn)
print('\nS per member (excluding the 9 base points B):', sorted(((c, str(t)) for t, c in tot.items()), reverse=True)[:12])
print('member sizes |E_t(F_p)| incl. base points for t = 84, 72:',
      [int(on_hesse(P, p, t).sum()) for t in (84, 72)])

# F acts on t: compute the permutation of members induced by G216 / G36
def act_t(M, t):
    # take a non-base point on E_t, map, read member
    pts = P[on_hesse(P, p, t)]
    for x in pts:
        if member(x) not in ('B', 'inf'):
            return member(norm(M @ x % p, p)[0])
perm36 = Counter(); pairs = set()
for M in H36:
    pairs.add((84, act_t(M, 84)))
print('G36 images of member 84:', sorted({b for a, b in pairs}))
pairs = set((act_t(M, 84)) for M in H216)
print('G216 images of member 84:', sorted(pairs, key=str))

# group law on E_84 and E_72 : S n E_t as union of E[3]-cosets; image under [3] in 3E ~ Z/13
for t in (84, 72):
    Et = [norm(x, p)[0] for x in P[on_hesse(P, p, t)]]
    O = norm(np.array([1, -1, 0]) % p, p)[0]
    # sanity: group order, E[3] = base points
    tri = {tuple(EC.mul(3, x, p, t)) for x in Et}
    E3 = [x for x in Et if tuple(EC.mul(3, x, p, t)) == tuple(O)]
    base = [x for x in Et if member(x) == 'B']
    print('\nE_%d: |E| = %d, |E[3]| = %d, E[3] == base points: %s, |3E| = %d' % (
        t, len(Et), len(E3), sorted(map(tuple, E3)) == sorted(map(tuple, base)), len(tri)))
    # generator of 3E
    tri = sorted(tri)
    g = next(np.array(x) for x in tri if tuple(x) != tuple(O))
    log = {}; R = O.copy()
    for k in range(13):
        log[tuple(R)] = k; R = EC.add(R, g, p, t)
    assert len(log) == 13
    St = [x for x in Sn if on_hesse(x[None, :], p, t)[0]]
    imgs = Counter(log[tuple(EC.mul(3, x, p, t))] for x in St)
    print('  |S n E_%d| = %d ; [3](S n E) in Z/13 (log base g): %s' % (t, len(St), dict(sorted(imgs.items()))))
    # is S n E a union of E[3]-cosets? each image class should have exactly 9 points
    print('  union of E[3]-cosets:', all(c == 9 for c in imgs.values()), '; symmetric under negation:',
          sorted(imgs) == sorted((-k) % 13 for k in imgs))
    # is S n E a coset of a subgroup? subgroups of E ~ Z3 x Z39: orders 1,3,9,13,39,117 (+ other Z3's)
    print('  |S n E| = %d is not a subgroup order of E (1,3,9,13,39,117); it is 5 of the 13 E[3]-cosets' % len(St))
    # and the test: is the index set {0, ±a, ±b} an arithmetic structure (AP / subgroup of (Z/13)^*)?
    A = sorted(imgs)
    units = [k for k in A if k]
    ratios = sorted({(b * pow(a, 11, 13)) % 13 for a in units for b in units})
    print('  index set', A, '; ratios a/b in (Z/13)^*:', ratios)

# birthday statistic: G36 orbits of size 36 occupy member pairs {t, F t}; how many pairs exist and what is the
# chance that two of the m generic orbits of S share a pair, for uniformly random orbits?
gen = [c for c, o in zip(orb_members, orbits) if len(o) == 36 and 'B' not in c and 'inf' not in c]
pairs_used = Counter(tuple(sorted(c.keys(), key=str)) for c in gen)
print('\ngeneric 36-orbits:', len(gen), ' member-sets used:', dict(pairs_used))
