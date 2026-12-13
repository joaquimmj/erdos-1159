"""Hybrid family: S = (union of H-orbits, H <= Hesse group: H9 = translations by E[3] on every member, or
G36 = H9 x| <F>)  U  R (free remainder).  Every H9-orbit off the base triangle is one E[3]-coset on one Hesse
member, so the core is a union of subgroup-cosets on several Hesse members (G36: cosets {+-a}+E[3] on a member
pair {t, Ft}).
Step 1 (lscore.c): invariant core with every line load <= K and few empty lines.
Step 2 (CP-SAT, 1 worker): minimum free remainder R hitting every empty line, keeping every load <= K.
usage: hybrid.py p K group secs_ls secs_cp seed [outfile]"""
import sys, os, subprocess, time, tempfile, numpy as np
from collections import Counter
from pg import *
sys.path.insert(0, os.path.join(REPO, 'compute', 'sweep'))
import groups3 as GR

HERE = os.path.dirname(os.path.abspath(__file__))


def gens(p, name):
    w = root3(p)
    T = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]; D = [[1, 0, 0], [0, w, 0], [0, 0, w * w % p]]
    Fm = [[1, 1, 1], [1, w, w * w % p], [1, w * w % p, w]]
    if name == 'H9':
        return [np.array(T), np.array(D)]
    if name == 'H18':           # H9 x| <-1> ; -1 = (x,y,z) -> (x,z,y) = F^2 up to scalar
        return [np.array(T), np.array(D), np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])]
    if name == 'G36':
        return [np.array(T), np.array(D), np.array(Fm)]
    raise ValueError(name)


def orbit_labels(P, p, G, dual=False):
    N = len(P); par = np.arange(N)
    def find(a):
        r = a
        while par[r] != r: r = par[r]
        while par[a] != r: par[a], a = r, par[a]
        return r
    for g in G:
        M = inv3(g, p).T % p if dual else g % p
        img = index_of(P @ M.T % p, p)
        for a in range(N):
            ra, rb = find(a), find(int(img[a]))
            if ra != rb: par[ra] = rb
    roots = np.array([find(a) for a in range(N)])
    _, lab = np.unique(roots, return_inverse=True)
    return lab


def line_points(l, p):
    """indices of the p+1 points on line l (dual vector)."""
    l = np.asarray(l) % p
    # basis of the null space
    cands = [np.cross(l, e) % p for e in np.eye(3, dtype=np.int64)]
    A = next(c for c in cands if c.any())
    B = next(c for c in cands if (np.cross(A, c) % p).any())
    s = np.arange(p)[:, None]
    pts = np.vstack([(A[None, :] + s * B[None, :]) % p, B[None, :]])
    return index_of(pts, p)


def build_instance(p, P, plab, llab):
    nP = plab.max() + 1; nL = llab.max() + 1
    psz = np.bincount(plab, minlength=nP); lsz = np.bincount(llab, minlength=nL)
    reps = np.zeros(nL, dtype=np.int64); seen = np.zeros(nL, bool)
    for i, l in enumerate(llab):
        if not seen[l]: seen[l] = True; reps[l] = i
    rows = []
    for L in range(nL):
        on = line_points(P[reps[L]], p)
        c = Counter(plab[on].tolist())
        rows.append((int(lsz[L]), sorted(c.items())))
    return psz, rows, reps


def remainder(p, P, core_idx, K, secs, seed=0):
    from ortools.sat.python import cp_model
    S = P[core_idx]
    L = loads(S, p, P)
    if L.max() > K:
        return None, 'core overload'
    empty = np.nonzero(L == 0)[0]
    if len(empty) == 0:
        return [], 'no empty lines'
    incore = np.zeros(len(P), bool); incore[core_idx] = True
    cand = set()
    eline = {}
    for l in empty:
        on = [int(i) for i in line_points(P[l], p) if not incore[i]]
        eline[int(l)] = on; cand.update(on)
    cand = sorted(cand)
    # capacity: lines whose core load + (#cand on line) > K
    C = np.array(cand, dtype=np.int64)
    Lc = loads(P[C], p, P)
    tight = np.nonzero(L + Lc > K)[0]
    m = cp_model.CpModel(); y = {i: m.NewBoolVar('y%d' % i) for i in cand}
    for l, on in eline.items():
        m.AddBoolOr([y[i] for i in on])
    cset = set(cand)
    for l in tight:
        on = [int(i) for i in line_points(P[l], p) if int(i) in cset]
        m.Add(sum(y[i] for i in on) <= int(K - L[l]))
    m.Minimize(sum(y.values()))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 1
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        R = [i for i in cand if sv.Value(y[i])]
        return R, '%s |R|=%d LB=%d empty_lines=%d cand=%d tight=%d' % (
            sv.StatusName(st), len(R), int(sv.BestObjectiveBound()), len(empty), len(cand), len(tight))
    return None, '%s empty_lines=%d cand=%d' % (sv.StatusName(st), len(empty), len(cand))


def main():
    p, K, gname = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    sls, scp, seed = float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
    out = sys.argv[7] if len(sys.argv) > 7 else None
    t0 = time.time()
    P = all_points(p); G = gens(p, gname)
    plab = orbit_labels(P, p, G); llab = orbit_labels(P, p, G, dual=True)
    psz, rows, reps = build_instance(p, P, plab, llab)
    fd, inst = tempfile.mkstemp(suffix='.inst'); os.close(fd)
    with open(inst, 'w') as f:
        f.write('%d %d\n' % (len(psz), len(rows)))
        f.write('\n'.join(str(int(s)) for s in psz) + '\n')
        for sz, lst in rows:
            f.write('%d %d %s\n' % (sz, len(lst), ' '.join('%d %d' % (o, w) for o, w in lst)))
    KC = int(os.environ.get('KCORE', K))   # cap used for the core (KCORE = K-1 leaves slack for the remainder)
    r = subprocess.run([os.path.join(HERE, 'lscore'), inst, str(KC), str(seed), str(sls)], capture_output=True, text=True)
    os.unlink(inst)
    lines = r.stdout.splitlines()
    best = int(lines[0].split()[2]); sol = [int(v) for v in lines[1].split()[1:]]
    core = np.nonzero(np.isin(plab, sol))[0]
    msg = ('Kcore=%d ' % KC) + 'p=%d K=%d group=%s nPorb=%d nLorb=%d core=%d (orbits %d) core_empty_lines=%d' % (
        p, K, gname, len(psz), len(rows), len(core), len(sol), best)
    if best < 0:
        print('RESULT', msg, 'NO_CORE'); return
    R, info = remainder(p, P, core, K, scp, seed)
    msg += ' remainder: ' + info
    if R is not None:
        Sfin = np.concatenate([core, np.array(R, dtype=np.int64)])
        Lf = loads(P[Sfin], p, P)
        ok = Lf.min() >= 1 and Lf.max() <= K
        msg += ' |S|=%d final_loads=[%d,%d] %s' % (len(Sfin), Lf.min(), Lf.max(), 'OK' if ok else 'FAIL')
        if ok and out:
            with open(out, 'w') as f:
                f.write('# PG(2,%d) (1..%d)-set: %s-invariant core (%d pts) + free remainder (%d pts)\n' % (p, K, gname, len(core), len(R)))
                f.write('# remainder points are the last %d lines\n' % len(R))
                for v in P[Sfin]: f.write('%d %d %d\n' % tuple(v))
    print('RESULT', msg, 't=%.0f' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
