"""usage: python3 run.py WHICH OUTFILE [V1_QMAX] [FRAMES]"""
import sys, time, json, random, math
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import numpy as np
from sets import collect
from geom import cap, from_proj
from weights import Instance, dmin_sep, dmin_hom, V1


def to_proj(S):
    aff, ide = S
    return [(x, y, 1) for (x, y) in aff] + [((1, m, 0) if m < 10 ** 9 else None) for m in ide]


def reframe(F, S, rng):
    q = F.q
    pts = [(x, y, 1) for (x, y) in S[0]] + [(1, m, 0) if m < q else (0, 1, 0) for m in S[1]]
    while True:
        g = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        # determinant over F
        def mul(a, b): return int(F.mul[a, b])
        def add(a, b): return int(F.add[a, b])
        def sub(a, b): return F.sub(a, b)
        det = 0
        for (i, j, k, s) in ((0, 1, 2, 1), (1, 2, 0, 1), (2, 0, 1, 1), (0, 2, 1, -1), (1, 0, 2, -1), (2, 1, 0, -1)):
            t = mul(mul(g[0][i], g[1][j]), g[2][k])
            det = add(det, t) if s > 0 else sub(det, t)
        if det:
            break
    new = []
    for P in pts:
        v = []
        for r in range(3):
            s = 0
            for c in range(3):
                s = add(s, mul(g[r][c], P[c]))
            v.append(s)
        new.append(tuple(v))
    return from_proj(F, new)


def main():
    which, outf = sys.argv[1], sys.argv[2]
    v1q = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    frames = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    rng = random.Random(1159)
    with open(outf, "w") as fo:
        for F, fam, name, S in collect(which):
            t0 = time.time()
            q = F.q
            n = len(S[0]) + len(S[1])
            lo, C = cap(F, S)
            I = Instance(F, S)
            ds = dmin_sep(I)
            dh = dmin_hom(I, start=ds)
            # check that hom is unsolvable for all D < ds as well (scan from 0 is implied by sep <= hom inclusion)
            rec = dict(q=q, p=F.p, family=fam, name=name, C=C, size=n, n_ideal=len(S[1]), D_sep=ds, D_hom=dh,
                       D_count=math.ceil(q * (q + 1) / n) - 1, ratio_hom=round(dh / q, 3))
            # V2: only lines with |S cap L| <= 2 (scan from 0)
            loads = set(I.load.tolist()) | {len(S[1])}
            rec["loads"] = sorted(loads)
            rec["all_loads_1_mod_p"] = all(l % F.p == 1 for l in I.load.tolist())
            rec["n_small_lines"] = int((I.load <= 2).sum())
            rec["V2_D_hom"] = dmin_hom(I, start=0, only_small=True)
            if F.h > 1 and F.p == 3:
                rec["V3_D_hom_F3"] = dmin_hom(I, start=dh, prime_coeffs=True)
            if q <= v1q:
                rec["V1_D"] = V1(I).dmin(lo=ds)
            if frames:
                fr = []
                for t in range(frames):
                    S2 = reframe(F, S, rng)
                    I2 = Instance(F, S2)
                    d2s = dmin_sep(I2)
                    fr.append((d2s, dmin_hom(I2, start=d2s)))
                rec["frames_sep_hom"] = fr
                rec["frames_hom_min"] = min(b for a, b in fr)
                rec["frames_hom_max"] = max(b for a, b in fr)
            rec["sec"] = round(time.time() - t0, 2)
            fo.write(json.dumps(rec) + "\n")
            fo.flush()
            print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
