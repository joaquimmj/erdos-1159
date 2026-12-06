"""Exhaustiveness checks for the split of compute/c826_t48 (NOTE.md §2), independent of pencilreps826.py's lex-min rule.
 (1) Burnside: the number of PGL(2,13)-orbits of pencils at P0 (labelings of the 14 lines through P0 by their sizes:
     5 tangents, 1 two-secant, 8 four-secants, no three-secant) is 10 = the number of lines of reps.txt; and reps.txt
     is what `pencilreps826.py 6 4 1 0` prints.  Self-test of the count: 14 for ../c724_t39 (6 tangents, 1 three-, 7 four-
     secants) and 236 for ../c624_t36 (5 tangents, 1 two-, 2 three-, 6 four-secants), the lengths of their reps.txt.
 (2) Lemma R4 (ENCODING.md §12.4) at p = 13: every 3-set {q, r, w} of F_13 has an ordering with t = (w-q)/(r-q) in {2,3,4};
     the anharmonic orbits on {2..12} are {2,7,12}, {3,5,6,8,9,11}, {4,10}.
 (3) item index map of run.sh / accept826.py: idx -> (rep, t, Z) is a bijection onto reps x {2,3,4} x C({1..12},3).
usage: python3 split826.py"""
import itertools, os, subprocess, sys
from math import comb
p = 13; INF = p; PTS = list(range(p)) + [INF]; HERE = os.path.dirname(os.path.abspath(__file__))
def act(m, x):
    a, b, c, d = m
    if x == INF: return INF if c == 0 else a * pow(c, -1, p) % p
    num, den = (a*x + b) % p, (c*x + d) % p
    return INF if den == 0 else num * pow(den, -1, p) % p
perms = {tuple(act(m, x) for x in PTS) for m in itertools.product(range(p), repeat=4) if (m[0]*m[3] - m[1]*m[2]) % p}
assert len(perms) == (p+1)*p*(p-1) == 2184
def fixed(perm, counts):   # labelings constant on the cycles of perm with the given multiplicities of labels
    seen, cyc = set(), []
    for x in range(len(perm)):
        if x in seen: continue
        n = 0; y = x
        while y not in seen: seen.add(y); y = perm[y]; n += 1
        cyc.append(n)
    ways = {tuple(counts): 1}
    for n in cyc:
        nw = {}
        for c, w in ways.items():
            for i in range(len(c)):
                if c[i] >= n:
                    c2 = list(c); c2[i] -= n; nw[tuple(c2)] = nw.get(tuple(c2), 0) + w
        ways = nw
    return ways.get(tuple(0 for _ in counts), 0)
orbs = lambda cnt: sum(fixed(g, cnt) for g in perms) // len(perms)
assert orbs((6, 1, 7)) == 14 and orbs((5, 1, 2, 6)) == 236   # self-test: ../c724_t39/reps.txt (14), ../c624_t36/reps.txt (236)
tot = sum(fixed(g, (5, 1, 8)) for g in perms); assert tot % len(perms) == 0
orbits = tot // len(perms)
reps = [l.split() for l in open(os.path.join(HERE, 'reps.txt')) if l.strip()]
out = subprocess.run([sys.executable, os.path.join(HERE, 'pencilreps826.py'), '6', '4', '1', '0'], capture_output=True, text=True).stdout.split('\n')
assert [l.split() for l in out if l.strip()] == reps
assert orbits == len(reps) == 10
for M, T, B2, B3 in reps:   # each rep: 6 four-secant, 4 tangent, 1 two-secant slopes among 2..12, no three-secant
    M, T, B2 = (set(map(int, x.split(','))) for x in (M, T, B2))
    assert B3 == '-' and len(M) == 6 and len(T) == 4 and len(B2) == 1 and M | T | B2 == set(range(2, p)) and len(M | T | B2) == 11
print(f'(1) Burnside: {orbits} PGL(2,{p})-orbits of pencils (5 tangents, 1 two-secant, 8 four-secants) = {len(reps)} reps in reps.txt')
inv = lambda x: pow(x, -1, p)
for q, r, w in itertools.combinations(range(p), 3):
    assert any((b - a) * inv(c - a) % p in (2, 3, 4) for a, c, b in itertools.permutations((q, r, w)))
orb = {frozenset({t, inv(t), (1 - t) % p, inv((1 - t) % p), t * inv((t - 1) % p) % p, (t - 1) * inv(t) % p}) for t in range(2, p)}
assert orb == {frozenset({2, 7, 12}), frozenset({3, 5, 6, 8, 9, 11}), frozenset({4, 10})}
print(f'(2) Lemma R4: all {comb(p, 3)} 3-sets of F_13 have an ordering with t in {{2,3,4}}; anharmonic orbits {sorted(map(sorted, orb))}')
Zs = list(itertools.combinations(range(1, 13), 3)); seen = set()
for i in range(10 * 3 * 220):
    g, z = divmod(i, 220); r, j = divmod(g, 3); seen.add((r + 1, (2, 3, 4)[j], Zs[z]))
assert len(Zs) == 220 and len(seen) == 6600 == len(reps) * 3 * comb(12, 3)
print('(3) item map: 6,600 indices <-> 10 reps x t in {2,3,4} x 220 sets Z (bijection)')
print('all checks passed')
