#!/usr/bin/env python3
"""Orbit representatives of slope configs (size vectors over c in GF(p)) under c -> beta c + delta (NOTE.md 3)."""
import itertools
def configs(p, counts):            # counts: dict size -> number of lines; all vectors with these counts
    out = []
    sz = sorted(counts)
    def rec(vec, left):
        if len(vec) == p:
            out.append(tuple(vec)); return
        for k in sz:
            if left[k]:
                left[k] -= 1; rec(vec + [k], left); left[k] += 1
    rec([], dict(counts)); return out
def image(vec, beta, delta, p):
    w = [None] * p
    for c, k in enumerate(vec): w[(beta * c + delta) % p] = k
    return tuple(w)
def reps(p, counts):
    seen, R = set(), []
    for v in configs(p, counts):
        if v in seen: continue
        orb = {image(v, b, d, p) for b in range(1, p) for d in range(p)}
        seen |= orb; R.append(min(orb))
    return sorted(R)
if __name__ == "__main__":
    import sys
    R = reps(13, {1: 8, 3: 2, 4: 3})
    print(len(R), len(configs(13, {1: 8, 3: 2, 4: 3})))
