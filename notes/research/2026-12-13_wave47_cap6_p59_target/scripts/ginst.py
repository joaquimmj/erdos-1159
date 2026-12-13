#!/usr/bin/env python3
"""Group-invariant cap-K search over the families of mygroups.py (reuses compute/lsinv/orbinc.c and lsinv.c).

usage: ginst.py p K specfile_or_comma_list outdir [ls_sec dfs_sec cpsat_sec minorb maxorb]
For each spec: generators -> orbinc (point/line orbits, orbit incidence) -> skip if the number of point orbits is
outside [minorb, maxorb] -> lsinv ls (ls_sec) -> lsinv dfs (dfs_sec) -> CP-SAT (cpsat_sec, 1 worker) if still open.
Every SOL is expanded to coordinates (BFS under the generators) and written to outdir/p{p}_K{K}_{spec}.txt.
Prints one RESULT line per spec. Verdicts: SOL (then verify the file!), EXHAUSTED/TRIVIAL_UNSAT/INFEASIBLE
(solver verdicts on G-invariant sets only, no certificate), NOSOL/DFS_TIMEOUT/UNKNOWN (no evidence).
Seeds of the local search: SEEDS env var (comma list, default 1), one ls run per seed.
Binaries: BIN env var (directory holding orbinc and lsinv compiled from compute/lsinv/*.c).
"""
import os, sys, subprocess, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mygroups as MG  # noqa: E402
BIN = os.environ.get('BIN', HERE)


def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
    raise ValueError('zero')


def expand(p, gens, reps):
    out = set()
    for r in reps:
        s = norm(r, p)
        if s in out: continue
        out.add(s); fr = [s]
        while fr:
            nf = []
            for v in fr:
                for g in gens:
                    w = norm([g[i][0] * v[0] + g[i][1] * v[1] + g[i][2] * v[2] for i in range(3)], p)
                    if w not in out: out.add(w); nf.append(w)
            fr = nf
    return sorted(out)


def read_inst(fn):
    with open(fn) as f:
        ln = f.readline()
        while ln.startswith('c'): ln = f.readline()
        nP, nR = map(int, ln.split())
        reps = [tuple(map(int, f.readline().split())) for _ in range(nP)]
        rows = []
        for _ in range(nR):
            a = list(map(int, f.readline().split())); k = a[0]
            rows.append([(a[1 + 2 * i], a[2 + 2 * i]) for i in range(k)])
    return reps, rows


def cpsat(reps, rows, K, sec):
    from ortools.sat.python import cp_model
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in reps]
    for r in rows:
        e = sum(w * x[o] for o, w in r)
        m.Add(e >= 1); m.Add(e <= K)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = sec; s.parameters.num_workers = 1
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'SOL', [i for i in range(len(reps)) if s.Value(x[i])]
    return ('INFEASIBLE' if st == cp_model.INFEASIBLE else 'UNKNOWN'), None


def run(p, K, spec, outdir, ls_sec, dfs_sec, cp_sec, minorb, maxorb):
    t0 = time.time()
    try:
        gens = MG.gens_for(spec, p)
    except (AssertionError, ValueError) as e:
        return f'RESULT p={p} K={K} spec={spec} ERR {e}'
    fd, gf = tempfile.mkstemp(suffix='.gens'); os.close(fd)
    fd, inst = tempfile.mkstemp(suffix='.inst'); os.close(fd)
    with open(gf, 'w') as f:
        f.write(f'{len(gens)}\n')
        for g in gens: f.write(' '.join(str(x) for r in g for x in r) + '\n')
    r = subprocess.run([os.path.join(BIN, 'orbinc'), str(p), gf, str(maxorb), '20000000', inst], capture_output=True, text=True)
    os.unlink(gf)
    line = (r.stdout.strip().splitlines() or [''])[-1]
    if not line.startswith('ORBINC'):
        os.unlink(inst); return f'RESULT p={p} K={K} spec={spec} SKIP {line}'
    reps, rows = read_inst(inst)
    nP, nR = len(reps), len(rows)
    if nP < minorb:
        os.unlink(inst); return f'RESULT p={p} K={K} spec={spec} nP={nP} nR={nR} SKIP_FEW'
    verdict, sol, how = None, None, ''
    seeds = os.environ.get('SEEDS', '1').split(',')
    plan = [('ls', ls_sec, sd) for sd in seeds] + [('dfs', dfs_sec, '1')]
    for mode, sec, sd in plan:
        if sec <= 0: continue
        args = [os.path.join(BIN, 'lsinv'), inst, str(K), sd, str(sec), mode] + (['0'] if mode == 'dfs' else [])
        o = subprocess.run(args, capture_output=True, text=True).stdout.split('\n')[0]
        tag = o.split()[0] if o else 'ERR'
        if tag == 'SOL':
            verdict, sol, how = 'SOL', list(map(int, o.split()[1:])), f'{mode}(seed {sd})'; break
        if tag in ('EXHAUSTED', 'TRIVIAL_UNSAT'):
            verdict, how = tag, mode; break
        verdict, how = tag, mode
    if verdict not in ('SOL', 'EXHAUSTED', 'TRIVIAL_UNSAT') and cp_sec > 0 and nP <= 3000:
        v, s = cpsat(reps, rows, K, cp_sec)
        verdict, how = v, 'cpsat'
        if v == 'SOL': sol = s
    os.unlink(inst)
    extra = ''
    if verdict == 'SOL':
        pts = expand(p, gens, [reps[i][:3] for i in sol])
        fn = os.path.join(outdir, f'p{p}_K{K}_{spec.replace(":", "_")}.txt')
        with open(fn, 'w') as f:
            f.write(f'# PG(2,{p}) set with loads in [1,{K}], |S|={len(pts)}, invariant under {spec} (this note, ginst.py/{how})\n')
            for v in pts: f.write('%d %d %d\n' % v)
        extra = f' size={len(pts)} file={os.path.basename(fn)}'
    return f'RESULT p={p} K={K} spec={spec} nP={nP} nR={nR} {verdict} by={how} t={time.time() - t0:.1f}{extra}'


def main():
    p, K = int(sys.argv[1]), int(sys.argv[2])
    specarg, outdir = sys.argv[3], sys.argv[4]
    ls_sec, dfs_sec, cp_sec = (float(x) for x in (sys.argv[5:8] if len(sys.argv) > 7 else (20, 20, 20)))
    minorb = int(sys.argv[8]) if len(sys.argv) > 8 else 8
    maxorb = int(sys.argv[9]) if len(sys.argv) > 9 else 1500
    specs = open(specarg).read().split() if os.path.exists(specarg) else specarg.split(',')
    if specarg == 'NEW': specs = MG.candidate_new_specs(p, K)
    if specarg == 'NEWP': specs = MG.candidate_pruned_specs(p, K)
    os.makedirs(outdir, exist_ok=True)
    for s in specs:
        print(run(p, K, s, outdir, ls_sec, dfs_sec, cp_sec, minorb, maxorb), flush=True)


if __name__ == '__main__':
    main()
