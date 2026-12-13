"""Refutation tests: sets of the same size as a witness but with large C, and the D = 0 identity."""
import json, random
from cc import *


def squares(F):
    return sorted({int(F.M[a, a]) for a in range(1, F.q)})


def projective_triangle(F):
    pts = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for s in squares(F):
        ns = int(F.N[s])
        pts += [(0, 1, ns), (ns, 0, 1), (1, ns, 0)]
    return proj_to_set(F, pts)


def line_plus(F, k, rng):
    pts = [(t, t, 1) for t in range(F.q)] + [(1, 1, 0)]
    others = [P for P in all_points(F) if P not in pts]
    rng.shuffle(others)
    return proj_to_set(F, pts + others[:k])


if __name__ == "__main__":
    rng = random.Random(7)
    out = open("out_extra.jsonl", "w")
    jobs = []
    for (p, r) in ((11, 1), (13, 1), (3, 2), (17, 1)):
        F = Fq(p, r, next(irreducible_moduli(p, r)) if r > 1 else None)
        jobs.append(("proj_triangle", F, projective_triangle(F)))
    F13 = Fq(13)
    jobs.append(("line+7", F13, line_plus(F13, 7, rng)))      # |S| = 21 as hesse_p13_C5
    F11 = Fq(11)
    jobs.append(("line+9", F11, line_plus(F11, 9, rng)))      # |S| = 21 as q11_cap4
    for name, F, S in jobs:
        c = capof(F, S)
        ds = dmin_sep(F, S)
        dh = dmin_hom(F, S, start=ds)
        S2 = transform(F, S, random_frame(F, rng))
        s2 = dmin_sep(F, S2)
        rec = dict(name=name, q=F.q, size=len(S[0]) + len(S[1]), C=c[1], D_sep=ds, D_hom=dh,
                   frame=(s2, dmin_hom(F, S2, start=s2)), D_count=-(-F.q * (F.q + 1) // (len(S[0]) + len(S[1]))) - 1)
        print(json.dumps(rec), flush=True)
        out.write(json.dumps(rec) + "\n")
