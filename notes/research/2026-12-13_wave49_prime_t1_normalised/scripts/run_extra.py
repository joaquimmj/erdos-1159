"""Extra group-matched nulls where the full group has too few solutions: subgroups of the witness group
(p = 71: Klein's order-21 subgroup <T3, D7>; p = 97: hesse_sub), and a larger icosa null at p = 89.
usage: nice -n 19 python3 run_extra.py LSINV_DIR WORKDIR OUTJSONL"""
import os, sys, json
import numpy as np
LS = sys.argv[1]; WORK = sys.argv[2]; OUT = sys.argv[3]
sys.path.insert(0, LS)
import groups
_orig = groups.gens_for


def gens_for(spec, p):
    if spec == 'klein21':
        return [g for i, g in enumerate(_orig('klein', p)) if i < 2]     # T3 and D = diag(z, z^4, z^2)
    return _orig(spec, p)


groups.gens_for = gens_for
import build_instance as BI
BI.groups.gens_for = gens_for
import run_main as RM
from gowers_engine import dual_load, n3_split
from identify_groups import read, invariant

if __name__ == '__main__':
    rng = np.random.default_rng(5050)
    fh = open(OUT, 'a')
    for p, spec, n in [(71, 'klein21', 6), (97, 'hesse_sub', 6), (89, 'icosa', 12)]:
        S = sorted(read(RM.wpath(p), p))
        assert invariant(set(S), gens_for(spec, p), p)
        nulls = RM.null_group(p, spec, 7, len(S), rng, n, set(S))
        if len(nulls) < 3:
            nulls += RM.null_group(p, spec, 7, len(S), rng, n - len(nulls), set(S), window=10.0)
        for sp, T in nulls:
            r = n3_split(dual_load(np.array(T), p), p)
            RM.record(fh, p=p, kind='null_group', spec=sp, s=len(T), **r)
            print(p, sp, len(T), r, flush=True)
