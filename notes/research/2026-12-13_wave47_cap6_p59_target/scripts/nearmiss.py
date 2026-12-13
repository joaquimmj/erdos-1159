#!/usr/bin/env python3
"""Symmetric near-miss + asymmetric repair: CP-SAT finds a G-invariant set minimising the number of violated LINES
(line-orbit sizes as weights), the set is expanded to coordinates and used as the start of the unrestricted local
search lsfull (which may break the symmetry).

usage: nearmiss.py p K spec outfile cpsat_sec
Writes outfile (coordinates of the best invariant set found) and prints "NEARMISS p= K= spec= violated_lines= size=".
Binaries: BIN env var (orbinc from compute/lsinv/orbinc.c).
"""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mygroups as MG  # noqa: E402
from ginst import read_inst, expand, norm  # noqa: E402
BIN = os.environ.get('BIN', HERE)


def cof(M, p):
    a = M
    c = [[(a[1][1] * a[2][2] - a[1][2] * a[2][1]), -(a[1][0] * a[2][2] - a[1][2] * a[2][0]), (a[1][0] * a[2][1] - a[1][1] * a[2][0])],
         [-(a[0][1] * a[2][2] - a[0][2] * a[2][1]), (a[0][0] * a[2][2] - a[0][2] * a[2][0]), -(a[0][0] * a[2][1] - a[0][1] * a[2][0])],
         [(a[0][1] * a[1][2] - a[0][2] * a[1][1]), -(a[0][0] * a[1][2] - a[0][2] * a[1][0]), (a[0][0] * a[1][1] - a[0][1] * a[1][0])]]
    return [[x % p for x in r] for r in c]


def main():
    p, K, spec, outf, sec = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5])
    gens = MG.gens_for(spec, p)
    fd, gf = tempfile.mkstemp(); os.close(fd); fd, inst = tempfile.mkstemp(); os.close(fd)
    with open(gf, 'w') as f:
        f.write(f'{len(gens)}\n')
        for g in gens: f.write(' '.join(str(x) for r in g for x in r) + '\n')
    subprocess.run([os.path.join(BIN, 'orbinc'), str(p), gf, '20000', '20000000', inst], capture_output=True, check=True)
    reps, rows = read_inst(inst)
    os.unlink(gf); os.unlink(inst)
    # line-orbit sizes: orbit of a line through a representative row is not stored, so compute sizes by solving
    # sum_r size_r * w_ro = size_o * (p+1) is avoided; instead count via the dual action on all lines.
    dual = [cof(g, p) for g in gens]
    # every line meets the orbits; we identify each line's orbit by BFS over all lines
    allL = {}
    oid = 0
    N = p * p + p + 1
    lines = []
    for a in range(p):
        for b in range(p): lines.append((a, b, 1))
    for a in range(p): lines.append((a, 1, 0))
    lines.append((1, 0, 0))
    lines = [norm(L, p) for L in lines]
    for L in lines:
        if L in allL: continue
        allL[L] = oid; fr = [L]
        while fr:
            nf = []
            for v in fr:
                for g in dual:
                    w = norm([g[i][0] * v[0] + g[i][1] * v[1] + g[i][2] * v[2] for i in range(3)], p)
                    if w not in allL: allL[w] = oid; nf.append(w)
            fr = nf
        oid += 1
    assert oid == len(rows), (oid, len(rows))
    # the row order of orbinc is unknown here; match by the multiset signature is unsafe, so weight rows by the
    # size distribution: compute size of each row from the incidence identity (exact, by least squares rounding)
    from collections import Counter
    sizes_sorted = sorted(Counter(allL.values()).values())
    # incidence identity: sum_r size_r * w_ro = |o| * (p+1); solve with CP-SAT as integer equalities
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    sz = [m.NewIntVar(1, N, '') for _ in rows]
    col = [[] for _ in reps]
    for r, row in enumerate(rows):
        for o, w in row: col[o].append((r, w))
    for o, rep in enumerate(reps):
        m.Add(sum(w * sz[r] for r, w in col[o]) == rep[3] * (p + 1))
    m.Add(sum(sz) == N)
    x = [m.NewBoolVar('') for _ in reps]
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 30; s.parameters.num_workers = 1
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) and sorted(s.Value(v) for v in sz) == sizes_sorted:
        size = [s.Value(v) for v in sz]
    else:
        size = [1] * len(rows)
        print('WARN line-orbit sizes not identified, unweighted', file=sys.stderr)
    m2 = cp_model.CpModel(); x = [m2.NewBoolVar('') for _ in reps]; obj = []
    for r, row in enumerate(rows):
        e = sum(w * x[o] for o, w in row)
        u = m2.NewBoolVar(''); ov = m2.NewIntVar(0, p + 1, '')
        m2.Add(e + u >= 1); m2.Add(e - ov <= K)
        obj.append(size[r] * (u + ov))
    m2.Minimize(sum(obj))
    s2 = cp_model.CpSolver(); s2.parameters.max_time_in_seconds = sec; s2.parameters.num_workers = 1
    st = s2.Solve(m2)
    chosen = [i for i in range(len(reps)) if s2.Value(x[i])]
    pts = expand(p, gens, [reps[i][:3] for i in chosen])
    with open(outf, 'w') as f:
        f.write(f'# near-miss {spec} p={p} K={K} objective={int(s2.ObjectiveValue())}\n')
        for v in pts: f.write('%d %d %d\n' % v)
    print(f'NEARMISS p={p} K={K} spec={spec} nP={len(reps)} violated_weight={int(s2.ObjectiveValue())} '
          f'bound={int(s2.BestObjectiveBound())} size={len(pts)} status={s2.StatusName(st)}', flush=True)


if __name__ == '__main__':
    main()
