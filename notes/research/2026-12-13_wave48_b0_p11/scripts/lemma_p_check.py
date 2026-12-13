"""Computational check of the Lemma-P cube reduction at q = 5 and q = 9 (where B0 sets exist).
usage: lemma_p_check.py ENUM_BIN q
Builds the Lemma-P cubes (column 0 = column 1 = {0,1}, column c = {a, a+1}, c over representatives of the
S3-orbits {c, 1-c, 1/c, ...} on F_q minus {0,1}, a over representatives of a ~ -a), enumerates every B0 model
in every cube with enum_mom.c, expands the slope sets I, and counts G-orbits (G as in W45 classify.py,
including Frobenius at q = 9).  Lemma P predicts that every G-orbit of B0 sets meets some cube, i.e. the
number of orbits found equals the known total (q = 5: 10, W43; q = 9: 7, W45)."""
import itertools, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gf import GF
from run_mom import run
from classify_w45 import group, point_maps, model_points


def cubes(F):
    q = F.q
    seen, creps = set(), []
    for c in range(2, q):
        if c in seen:
            continue
        orb = {c}
        while True:
            new = set(orb)
            for t in orb:
                new.add(F.sub[1][t])
                new.add(F.inv[t])
            if new == orb:
                break
            orb = new
        seen |= orb
        creps.append(c)
    seen, areps = set(), []
    for a in range(q):
        if a not in seen:
            seen |= {a, F.neg[a]}
            areps.append(a)
    return [["0:0,1", "1:0,1", f"{c}:{min(a, F.add[a][1])},{max(a, F.add[a][1])}"] for c in creps for a in areps]


def main():
    binp, q = sys.argv[1], int(sys.argv[2])
    F = GF(q)
    phis, els = group(F)
    P = point_maps(F, phis, els)
    canon = set()
    tot = 0
    cl = cubes(F)
    for cube in cl:
        err, dt, A = run(binp, q, 4, 1, cube)
        for line in A:
            left, right = line[1:].split("|")
            cols = list(map(int, left.split()))
            forced, free = map(int, right.split())
            fl = [m for m in range(q) if free >> m & 1]
            fs = [m for m in range(q) if forced >> m & 1]
            for r in range(len(fl) + 1):
                for ex in itertools.combinations(fl, r):
                    I = sorted(fs + list(ex))
                    if not 1 <= len(I) <= 4:
                        continue
                    tot += 1
                    pts = np.array(model_points({"cols": cols, "I": I}, q))
                    imgs = np.sort(P[:, pts], axis=1)
                    canon.add(min(map(tuple, imgs.tolist())))
        print(" ".join(cube), f"affine={len(A)}", f"{dt:.1f}s", flush=True)
    print(f"q={q}: {len(cl)} cubes, {tot} models, {len(canon)} G-orbits")


if __name__ == "__main__":
    main()
