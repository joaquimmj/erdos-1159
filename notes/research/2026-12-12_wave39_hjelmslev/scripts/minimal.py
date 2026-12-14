"""Point-deletion-minimal obstructed sub-configurations ("local certificates").
For S with ob(S) != 0, delete points one at a time (random order) as long as the
remaining set is still obstructed.  The result M is obstructed and every M - {x}
lifts.  Reports |M|, the rich-line profile of M, and the excess
eqs(M) - (2|M| - 8)  (equations minus the generic rank of J).
usage: python3 minimal.py  (runs the built-in list) > ../data/minimal.txt"""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hj import *

R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))


def obz(F, pts):
    return obstruction(F, pts)["ob_zero"]


def shrink(F, pts, seed=0):
    rng = random.Random(seed)
    cur = list(pts)
    # fast phase: try deleting blocks of points
    blk = max(1, len(cur) // 8)
    while blk >= 1:
        changed = True
        while changed:
            changed = False
            order = list(range(0, len(cur), blk))
            rng.shuffle(order)
            for st in order:
                if st >= len(cur):
                    continue
                trial = cur[:st] + cur[st + blk:]
                if len(trial) >= 4 and not obz(F, trial):
                    cur = trial
                    changed = True
                    break
        blk //= 2
    return cur


def describe(F, M):
    st = obstruction(F, M)
    return "|M|=%d rich=%d eqs=%d excess=%d hist=%s" % (len(M), st["rich"], st["eqs"], st["eqs"] - (2 * len(M) - 8), st["hist"])


def constrA(F):
    sub = set(F.powe(a, F.p - 1) for a in range(1, F.q))
    nu = next(a for a in range(1, F.q) if a not in sub)
    pts = [(x, F.powe(x, F.p), 1) for x in range(F.q)] + [(x, int(F.mul(nu, F.powe(x, F.p))), 1) for x in range(F.q)] + [(0, 1, 0)]
    return sorted(set(pts))


def baer(F):
    sub = F.frob_fixed(1)
    allp = [(x, y, 1) for x in range(F.q) for y in range(F.q)] + [(1, m, 0) for m in range(F.q)] + [(0, 1, 0)]
    return [P for P in allp if all(c in sub for c in P)]


def random_set(F, n, seed):
    rng = random.Random(seed)
    allp = [(x, y, 1) for x in range(F.q) for y in range(F.q)] + [(1, m, 0) for m in range(F.q)] + [(0, 1, 0)]
    return rng.sample(allp, n)


if __name__ == "__main__":
    jobs = []
    F9, F27 = GF(3, 2), GF(3, 3)
    jobs += [("Baer PG(2,9)", F9, baer(F9)), ("A(3,2,1) q=9", F9, constrA(F9)), ("A(3,3,1) q=27", F27, constrA(F27))]
    for s in range(3):
        jobs.append(("random n=18 q=9 seed%d" % s, F9, random_set(F9, 18, s)))
        jobs.append(("random n=54 q=27 seed%d" % s, F27, random_set(F27, 54, s)))
    wit = [(13, "results/q13_cap5.txt"), (11, "notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_11_cap5_s33_1.txt"),
           (17, "notes/research/2026-12-10_wave9_construct_triangle/W9-construct/twit/torus_p17_r3_C5.txt"),
           (23, "notes/research/2026-12-10_wave9_construct_triangle/W9-construct/wit/p23_K5_draft.txt"),
           (31, "notes/research/2026-12-10_wave15_growth_squareorder/W15-growth/wit/p31_K5_octa.txt"),
           (41, "notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt"),
           (61, "notes/research/2026-12-10_wave9_construct_triangle/W9-construct/wit/p61_K6_w2.txt")]
    for p, path in wit:
        F = GF(p)
        pts = sorted(set(read_points(os.path.join(R, path), p)))
        jobs.append(("witness p=%d n=%d %s" % (p, len(pts), os.path.basename(path)), F, pts))
        for s in range(2):
            jobs.append(("random p=%d n=%d seed%d" % (p, len(pts), s), F, random_set(F, len(pts), 100 + s)))
    for name, F, pts in jobs:
        t = time.time()
        if obz(F, pts):
            print("%-45s ob=0 (nothing to shrink)" % name, flush=True)
            continue
        sizes = []
        best = None
        for seed in range(3):
            M = shrink(F, pts, seed)
            sizes.append(len(M))
            if best is None or len(M) < len(best):
                best = M
        print("%-45s minimal sizes %s ; best: %s  t=%.0fs" % (name, sizes, describe(F, best), time.time() - t), flush=True)
