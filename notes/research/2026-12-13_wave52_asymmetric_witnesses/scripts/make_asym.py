"""Produce (1..C)-sets with trivial stabiliser by plain local search (pls.c, no symmetry) seeded from
perturbed invariant witnesses.
Perturbation with fraction f: keep a uniformly random (1-f)-fraction of the seed witness and add
round(f*s) uniformly random points of the plane; then run pls with cap C. f = 1 means "from a uniform
random set of the seed's size" (no witness information except |S|).
With FORBID=1 in the environment the removed seed points are forbidden for the search (otherwise the
cap-7 searches fall back onto the seed witness itself).
usage: [FORBID=1] [ROFF=first replicate index] python3 make_asym.py BUILD OUTDIR LOG p C seedrel f1,f2,.. reps secs
Writes OUTDIR/p{p}_C{C}_f{f}_r{r}.txt for every success, appends JSON lines to LOG."""
import sys, os, json, subprocess, time
import numpy as np
from pgcore import read_set, all_points, index_of, REPO


def main():
    build, outdir, log, p, C, rel, fs, reps, secs = sys.argv[1:10]
    p, C, reps, secs = int(p), int(C), int(reps), float(secs)
    fs = [float(x) for x in fs.split(',')]
    S = read_set(os.path.join(REPO, rel), p)
    s = len(S)
    P = all_points(p)
    sidx = set(index_of(S, p).tolist())
    os.makedirs(outdir, exist_ok=True)
    for f in fs:
        r0 = int(os.environ.get('ROFF', '0'))
        for r in range(r0, r0 + reps):
            rng = np.random.default_rng(int(1e6 * f) + 1000 * p + r)
            perm = rng.permutation(s)
            keep = S[perm[:int(round((1 - f) * s))]]
            removed = S[perm[int(round((1 - f) * s)):]]
            forbid = os.environ.get('FORBID') == '1'
            ffile = os.path.join(build, 'forb_%d_%d_%g_%d.txt' % (p, C, f, r))
            np.savetxt(ffile, removed if forbid else np.zeros((0, 3)), fmt='%d')
            add = P[rng.choice(len(P), int(round(f * s)), replace=False)]
            if forbid:
                ridx = set(index_of(removed, p).tolist())
                add = add[[int(v) not in ridx for v in index_of(add, p)]]
            init = np.unique(np.vstack([keep, add]), axis=0)
            fin = os.path.join(build, 'init_%d_%d_%g_%d.txt' % (p, C, f, r))
            np.savetxt(fin, init, fmt='%d')
            out = os.path.join(outdir, 'p%d_C%d_f%g_r%d%s.txt' % (p, C, f, r, '_fb' if os.environ.get('FORBID') == '1' else ''))
            t0 = time.time()
            res = subprocess.run(['nice', '-n', '19', os.path.join(build, 'pls'), str(p), str(C), str(secs),
                                  str(r + 1), fin, out, ffile], capture_output=True, text=True)
            cost, it, sec, size = res.stdout.split()
            rec = dict(p=p, C=C, seed=rel, f=f, r=r, forbid=forbid, s_seed=s, cost=int(cost), iters=int(it), secs=float(sec), s=int(size))
            if int(cost) == 0:
                T = read_set(out, p)
                rec['overlap_seed'] = int(len(sidx & set(index_of(T, p).tolist())))
                rec['file'] = os.path.relpath(out, os.path.join(REPO))
            else:
                if os.path.exists(out): os.remove(out)
            with open(log, 'a') as fh: fh.write(json.dumps(rec) + '\n')
            print(json.dumps(rec), flush=True)


if __name__ == '__main__':
    main()
