"""Positive controls at q = 9.
(1) every additive solution of additive.py (out/additive_q9.jsonl) is re-checked with plane_check (loads in [1,4],
    R not in S, pencil at R = (2,...,2,k));
(2) the W34-c1 family f = x^3, g = c x^3 + d x + e (+ two slope points): recount the 24 triples (c, d, e) and test
    whether each is in the additive family (it is, by construction: F = x^3, G = c x^3 + d x);
(3) classify the additive sets into the 7 B0 G-orbits of W45 (data copied: ../out/w45_q9_B0_orbits.json).
"""
import json, sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
from plane_check import Plane

F = GF(3, 2); q = 9
PL = Plane(F)


def build(fv, gv, I):
    S = [PL.affine(x, int(fv[x])) for x in range(q)] + [PL.affine(x, int(gv[x])) for x in range(q)]
    S += [PL.slope(m) for m in I]
    return S


def ok(S, k):
    if len(set(S)) != len(S):
        return False
    L = PL.loads(S)
    return L.min() >= 1 and L.max() <= 4 and PL.R not in S and PL.pencil(S, PL.R) == sorted([2] * q + [k])


sols = [json.loads(l) for l in open(sys.argv[1])]
bad = 0
for s in sols:
    gv = [int(F.add[g, s["c"]]) for g in s["G"]]
    if not ok(build(s["F"], gv, s["I"]), len(s["I"])):
        bad += 1
print("additive solutions:", len(sols), "failed recheck:", bad)

# (2) W34-c1 family
cube = [F.pw(x, 3) for x in range(q)]
fam = []
for c, d, e in itertools.product(range(q), repeat=3):
    gv = [int(F.add[F.add[F.mul[c, cube[x]], F.mul[d, x]], e]) for x in range(q)]
    if any(gv[x] == cube[x] for x in range(q)):
        continue
    for I in itertools.combinations(range(q), 2):
        if ok(build(cube, gv, I), 2):
            fam.append((c, d, e, I))
trip = sorted(set(t[:3] for t in fam))
print("W34-c1 family f=x^3, g=c x^3+dx+e: triples", len(trip), "c values", sorted(set(t[0] for t in trip)),
      "(triple, I) pairs", len(fam))
json.dump({"triples": trip, "pairs": fam}, open(sys.argv[2], "w"))
