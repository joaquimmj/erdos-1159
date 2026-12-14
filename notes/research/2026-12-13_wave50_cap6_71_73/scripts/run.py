#!/usr/bin/env python3
"""Group-invariant cap-C search over the families of families.py.

usage: run.py q C specs|ENUM_DG|ENUM_GL2T|ENUM_ALL outdir [ls_sec dfs_sec cp_sec maxorb]
  env NODEDUP=1 disables the orbit-signature dedupe; SEEDS (default "1"), BIN (directory with lsinv compiled from compute/lsinv/lsinv.c), TMP (scratch dir).
Pipeline per spec: gfplane.build (own Python orbit code) -> skip if a spec with the same orbit signature was already
run -> lsinv ls (one run per seed) -> lsinv dfs -> CP-SAT (1 worker).  Prints one RESULT line per spec.
Verdicts: SOL (witness written to outdir, verify it independently!), EXHAUSTED / TRIVIAL_UNSAT / INFEASIBLE (solver
verdicts on G-invariant sets only, no certificate), NOSOL / DFS_TIMEOUT / UNKNOWN (no evidence).
"""
import os, sys, subprocess, time, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gfplane, families as FM

BIN = os.environ.get('BIN', HERE)
TMP = os.environ.get('TMP', tempfile.gettempdir())


def cpsat(reps, rows, C, sec):
    from ortools.sat.python import cp_model
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in reps]
    for r in rows:
        e = sum(w * x[o] for o, w in r)
        m.Add(e >= 1); m.Add(e <= C)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = sec; s.parameters.num_workers = 1
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'SOL', [i for i in range(len(reps)) if s.Value(x[i])]
    return ('INFEASIBLE' if st == cp_model.INFEASIBLE else 'UNKNOWN'), None


def main():
    q, C = int(sys.argv[1]), int(sys.argv[2])
    arg, outdir = sys.argv[3], sys.argv[4]
    ls_sec, dfs_sec, cp_sec = (float(x) for x in (sys.argv[5:8] if len(sys.argv) > 7 else (10, 5, 10)))
    maxorb = int(sys.argv[8]) if len(sys.argv) > 8 else 1500
    F = gfplane.GF(q)
    if arg == 'ENUM_DG': specs = FM.enum_dg(q, C, maxorb)
    elif arg == 'ENUM_GL2T': specs = FM.enum_gl2t(q, C)
    elif arg == 'ENUM_ALL': specs = FM.enum_gl2t(q, C) + FM.enum_dg(q, C, maxorb)
    elif os.path.exists(arg): specs = open(arg).read().split()
    else: specs = arg.split(',')
    os.makedirs(outdir, exist_ok=True)
    seeds = os.environ.get('SEEDS', '1').split(',')
    seen = {}
    print(f'# q={q} C={C} nspecs={len(specs)} budgets ls={ls_sec}x{len(seeds)} dfs={dfs_sec} cp={cp_sec}', flush=True)
    for spec in specs:
        t0 = time.time()
        gens = FM.gens_for(F, spec)
        reps, rows, oid, pts = gfplane.build(F, gens)
        nP, nR = len(reps), len(rows)
        sig = (nP, nR, tuple(sorted(r[3] for r in reps)), tuple(sorted(len(r) for r in rows)))
        if sig in seen and not os.environ.get('NODEDUP'):
            print(f'RESULT q={q} C={C} spec={spec} nP={nP} nR={nR} DUP_OF {seen[sig]}', flush=True); continue
        seen[sig] = spec
        if nP > maxorb or nP < 8:
            print(f'RESULT q={q} C={C} spec={spec} nP={nP} nR={nR} SKIP', flush=True); continue
        inst = os.path.join(TMP, f'w50_{q}_{os.getpid()}.inst')
        gfplane.write_inst(inst, reps, rows, spec)
        verdict, sol, how = None, None, ''
        plan = [('ls', ls_sec, sd) for sd in seeds] + [('dfs', dfs_sec, '1')]
        for mode, sec, sd in plan:
            if sec <= 0: continue
            a = [os.path.join(BIN, 'lsinv'), inst, str(C), sd, str(sec), mode] + (['0'] if mode == 'dfs' else [])
            o = subprocess.run(a, capture_output=True, text=True).stdout.split('\n')[0]
            tag = o.split()[0] if o else 'ERR'
            if tag == 'SOL':
                verdict, sol, how = 'SOL', list(map(int, o.split()[1:])), f'{mode}/seed{sd}'; break
            if tag in ('EXHAUSTED', 'TRIVIAL_UNSAT'):
                verdict, how = tag, mode; break
            verdict, how = tag, mode
        if verdict not in ('SOL', 'EXHAUSTED', 'TRIVIAL_UNSAT') and cp_sec > 0:
            verdict, sol = cpsat(reps, rows, C, cp_sec); how = 'cpsat'
        os.unlink(inst)
        extra = ''
        if verdict == 'SOL':
            chosen = set(sol)
            S = sorted(pts[i] for i in range(len(pts)) if oid[i] in chosen)
            fn = os.path.join(outdir, f'q{q}_K{C}_{spec.replace(":", "_").replace("-", "n")}.txt')
            with open(fn, 'w') as f:
                f.write(f'# PG(2,{q}) set, loads in [1,{C}], |S|={len(S)}, invariant under {spec} (run.py/{how})\n')
                for v in S: f.write('%d %d %d\n' % v)
            extra = f' size={len(S)} file={os.path.basename(fn)}'
        print(f'RESULT q={q} C={C} spec={spec} nP={nP} nR={nR} {verdict} by={how} t={time.time() - t0:.1f}{extra}',
              flush=True)


if __name__ == '__main__':
    main()
