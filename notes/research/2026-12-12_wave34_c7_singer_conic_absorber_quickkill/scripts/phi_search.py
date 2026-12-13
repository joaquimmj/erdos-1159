"""Maximise phi = fraction of non-external lines over conics, for a set of Singer lines (union of H-orbits of lines,
H = Singer subgroup of order d) and for a random control set of the same size.
usage: phi_search.py p d residue1,residue2,... NRAND NCLIMB seed label   (writes one JSON line to stdout)
"""
import sys, json, time, numpy as np
import conic_lib as C, census

p, d = int(sys.argv[1]), int(sys.argv[2])
res = [int(x) for x in sys.argv[3].split(',')]
NRAND, NCLIMB, seed, label = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
N = p * p + p + 1; m = N // d; assert m * d == N
D, abc = census.getD(p)


def run(A, rng):
    F = C.features(A, p); n = len(A)
    t0 = time.time(); prog = {}
    best = []
    done = 0
    for target in (10 ** 4, 10 ** 5, NRAND):
        if target > NRAND: continue
        b = C.random_search(F, p, target - done, rng)
        best = sorted(best + b, key=lambda x: -x[0])[:20]; done = target
        prog[str(target)] = best[0][0] / n
    # hill climbing from the top random conics and from fresh random conics
    climbs = []
    starts = [s for _, s in best[:10]] + [rng.integers(0, p, 6) for _ in range(NCLIMB)]
    for s in starts:
        if C.det_s(s, p) == 0: continue
        sc, s2 = C.coord_ascent(F, s, p, rng)
        climbs.append((sc, s2.tolist()))
    climbs.sort(key=lambda x: -x[0])
    hc = [c[0] / n for c in climbs]
    return dict(n=n, phi_rand=prog, phi_climb_best=hc[0], phi_climb_median=float(np.median(hc)),
                best_s=climbs[0][1], secs=round(time.time() - t0, 1))


rng = np.random.default_rng(seed)
A = C.singer_lines(p, abc, res, m)
out = dict(label=label, p=p, d=d, m=m, residues=res, singer=run(A, rng))
# control: uniformly random lines (random nonzero vectors), same number
R = rng.integers(0, p, size=(len(A), 3)); R[(R == 0).all(1)] = [1, 0, 0]
out['control'] = run(R, rng)
print(json.dumps(out)); sys.stdout.flush()
