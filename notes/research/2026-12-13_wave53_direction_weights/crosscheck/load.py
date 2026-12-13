"""Witness loading. Paths relative to the repository root (four levels up). For q = p^r the field encoding of
each file is not assumed: every irreducible monic modulus is tried and those giving the stated cap are kept."""
import os
from cc import Fq, irreducible_moduli, proj_to_set, index_to_set, capof

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
NR = os.path.join(ROOT, "notes", "research")


def rd(path):
    return [l for l in open(os.path.join(ROOT, path)) if l.strip() and not l.lstrip().startswith("#")]


def load(path, p, r, kind, cap_hi):
    lines = rd(path)
    good = []
    for mod in (irreducible_moduli(p, r) if r > 1 else [None]):
        F = Fq(p, r, mod)
        if kind == "index":
            S = index_to_set(F, [int(t) for l in lines for t in l.split()])
        else:
            S = proj_to_set(F, [tuple(map(int, l.split()[:3])) for l in lines])
        c = capof(F, S)
        if c[0] >= 1 and c[1] <= cap_hi:
            good.append((mod, F, S, c))
    return good
