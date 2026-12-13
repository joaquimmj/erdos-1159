"""Quartic scan.
 (a) W16 cap-5 sets p = 29..43 (and p41 K5): general quartics by random 12-point nets
     (detection threshold reported) + Stab-invariant quartics; uniform and capped controls.
 (b) K7/K8 witnesses p >= 59: Stab-invariant quartics (exact for dim <= 4, else random nets),
     one RG control each.
Usage: python3 run_quartic.py PART NPARTS OUTFILE"""
import sys, json, time
import numpy as np
from run_main import one, rg_control, capped_random
from curves import *
import witnesses as W

build()


def main():
    part, nparts, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    jobs = [('a',) + j for j in W.W16S] + [('b',) + j for j in W.MAIN]
    with open(outf, 'a') as out:
        for ji, (grp, p, rel, C, src) in enumerate(jobs):
            if ji % nparts != part: continue
            S = read_set(W.path(rel), p); tag = rel.split('/')[-1].replace('.txt', '') + ('' if src != 'G36' else '_w49')
            G, _ = stabiliser(S, p); plane = Plane(p)
            rng = np.random.default_rng(2000 + p + ji)
            if grp == 'a':
                gb = 4e8
                one(p, S, G, 'W', 4, plane, 1, gb, True, out, tag, C)
                U = all_points(p)[rng.choice(p * p + p + 1, len(S), replace=False)]
                one(p, U, G, 'U', 4, plane, 5, gb, False, out, tag, C, exact_only=True)
                K = capped_random(p, len(S), C, rng)
                if K is not None:
                    one(p, K, G, 'K', 4, plane, 6, gb, False, out, tag, C, exact_only=True)
            else:
                one(p, S, G, 'W', 4, plane, 1, None, True, out, tag, C)
                if len(G) > 1 and p <= 103 and src == "sweep":
                    R = rg_control(S, G, p, rng)
                    one(p, R, G, 'RG', 4, plane, 2, None, True, out, tag, C)


if __name__ == '__main__':
    main()
