"""Brute-force check of Lemma 3.1 at q = 2, 3: multihomomorphisms from a single
(q+1)-ary edge (and, at q = 2, from two edges sharing one vertex) into PG(2,q)
with the 'ordered line' relation are exactly homomorphisms (all sets singletons)."""
import itertools
from planes import projective_plane

def check(q, edges, nv):
    F, P, L, _ = projective_plane(q)
    lines = set(L)
    def is_line(t):
        return len(set(t)) == q + 1 and frozenset(t) in lines
    n = len(P)
    # candidate sets per vertex: we only need to test whether some X_v has >= 2 elements;
    # build homs, then try enlarging one coordinate by one point.
    homs = []
    for t in itertools.product(range(n), repeat=nv):
        if all(is_line([t[i] for i in e]) for e in edges):
            homs.append(t)
    bad = 0
    for t in homs:
        for v in range(nv):
            for y in range(n):
                if y == t[v]: continue
                t2 = list(t); t2[v] = y
                if all(is_line([t2[i] for i in e]) for e in edges):
                    bad += 1  # {t[v], y} would be a 2-element X_v (all other X singletons)
    return len(homs), bad

print("q=2, one edge:", check(2, [(0, 1, 2)], 3))
print("q=3, one edge:", check(3, [(0, 1, 2, 3)], 4))
print("q=2, two edges sharing a vertex:", check(2, [(0, 1, 2), (0, 3, 4)], 5))
