#!/usr/bin/env python3
"""Search for G-invariant cap-K blocking sets of PG(2,p) over many groups G, within a wall-clock budget.

usage: driver.py p Klist budget_seconds outdir [workers]
  Klist: comma-separated caps, e.g. '7' or '6,7' (tried in increasing order, the budget split evenly; a witness for
  cap K also settles every larger cap, which is then skipped).

Steps
  1. Candidate groups at p (groups.candidate_specs): Singer subgroups C_d (every d > 1 dividing p^2+p+1, with and
     without Frobenius), the split tori kr:r (diag(g, g^r, 1), one r per class), torus:m and toruscyc:m
     (m | p-1, 3 <= m <= K-1), and tetra, octa, icosa, hesse, hesse_sub, klein where they exist. Groups whose estimated orbit count (p^2+p+1)/|G| is above MAXORB are dropped unbuilt.
  2. Build the orbit-incidence instances (build_instance.py + orbinc), skipping those with > MAXORB orbits or
     nL*(p+1) > MAXNZ. Instances live in a temporary directory, not in outdir.
  3. Priority: fewest point orbits first (the few-orbit regime where the wave-22 hits were), i.e. larger groups first.
  4. Round 0: complete search (lsinv dfs, no limit on the number of orbits) for every instance, short slice.
     It either finds a solution, or proves that no G-invariant cap-K set exists (EXHAUSTED: a statement about this
     G only), or times out. Rounds r >= 1: for every instance not yet settled, a local-search run (new seed,
     alternating initial density 25% / 5%) and a longer complete-search run, slice 60*2^(r-1) s (at most 3600 s).
     Runs go in parallel (workers processes) until the budget is spent.
  5. On the first solution: expand the chosen orbits to points, write outdir/p{p}_K{K}_{spec}.txt, print
     'WITNESS p=.. K=.. spec=.. size=.. x y z;x y z;...' and stop this K. The file holds only 'x y z' lines
     (no comment line, so that every verifier in the repo reads it as is).
Output lines: INSTANCE / SKIP / RESULT / WITNESS / SUMMARY. The driver does not verify: a hit is reported as
FOUND_UNVERIFIED, and run.sh runs the verifiers and prints the final VERDICT line. A timeout (NOSOL, DFS_TIMEOUT) is no evidence of anything;
EXHAUSTED and TRIVIAL_UNSAT only say that no set invariant under that particular group exists.
"""
import os, sys, time, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import groups, build_instance as B

MAXORB = int(os.environ.get('LSINV_MAXORB', 20000))
MAXNZ = float(os.environ.get('LSINV_MAXNZ', 1.2e7))
SLICE0 = float(os.environ.get('LSINV_SLICE0', 60))     # round-0 complete-search slice
SLICE1 = float(os.environ.get('LSINV_SLICE1', 60))     # round-1 slice, doubled every round
SLICEMAX = float(os.environ.get('LSINV_SLICEMAX', 3600))


def log(*a):
    print(*a, flush=True)


def run_pool(tasks, deadline, workers, on_done):
    """tasks: list of (key, argv, slice). Runs up to `workers` at once; each lsinv gets min(slice, time left).
    on_done(key, stdout, elapsed) -> True to stop everything. Returns True if stopped by on_done."""
    running = {}  # Popen -> (key, start)
    queue = list(tasks)
    stop = False
    while (queue or running) and not stop:
        while queue and len(running) < workers and not stop:
            left = deadline - time.time()
            if left < 5: queue = []; break
            key, argv, sl = queue.pop(0)
            argv = list(argv); argv[4] = f"{min(sl, left):.0f}"
            pr = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            running[pr] = (key, time.time())
        time.sleep(0.05)
        for pr in list(running):
            if pr.poll() is not None:
                key, st = running.pop(pr)
                out = pr.stdout.read()
                if on_done(key, out, time.time() - st): stop = True
            elif time.time() > deadline + 30:
                pr.kill()
    for pr in running:
        pr.kill(); pr.wait()
    return stop


def main():
    p = int(sys.argv[1]); Ks = sorted(int(k) for k in sys.argv[2].split(','))
    budget = float(sys.argv[3]); outdir = sys.argv[4]
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else (os.cpu_count() or 2)
    t_start = time.time(); end_all = t_start + budget
    os.makedirs(outdir, exist_ok=True)
    work = tempfile.mkdtemp(prefix=f'lsinv_p{p}_')
    B.ensure_binaries()
    N = p * p + p + 1
    log(f"DRIVER p={p} N={N} Ks={Ks} budget={budget:.0f}s workers={workers} maxorb={MAXORB} maxnz={MAXNZ:.0f}")

    # ---- build all instances once (they do not depend on K) ----
    specs = groups.candidate_specs(p, max(Ks))
    inst = {}  # spec -> dict
    for s in specs:
        est = N // groups.nominal_order(s, p)
        if est > MAXORB:
            log(f"SKIP p={p} spec={s} est_orbits={est} > maxorb"); continue
        if est * (p + 1) > MAXNZ:
            log(f"SKIP p={p} spec={s} est_orbits={est} est_incidences > maxnz"); continue
        t = time.time(); fn = os.path.join(work, s.replace(':', '_') + '.inst')
        r = B.build(p, s, fn, MAXORB, MAXNZ)
        if r['status'] != 'OK':
            log(f"SKIP p={p} spec={s} {r['msg']}")
            if os.path.exists(fn): os.unlink(fn)
            continue
        r.update(spec=s, file=fn, order=groups.nominal_order(s, p))
        inst[s] = r
        log(f"INSTANCE p={p} spec={s} |G|={r['order']} nP={r['nP']} nL={r['nL']} nz={r['nz']} build={time.time()-t:.1f}s")
    order = sorted(inst, key=lambda s: (inst[s]['nP'], -inst[s]['order'], s))
    log(f"BUILT {len(order)} instances in {time.time()-t_start:.0f}s; order: " + ' '.join(order))

    results = {}
    for ki, K in enumerate(Ks):
        k_deadline = time.time() + (end_all - time.time()) / (len(Ks) - ki)
        settled = {}   # spec -> verdict (EXHAUSTED / TRIVIAL_UNSAT)
        tried = {s: [] for s in order}
        found = []

        def on_done(key, out, el):
            spec, mode, seed = key
            first = (out.strip().splitlines() or ['(no output)'])[0]
            stat = next((l for l in out.splitlines() if l.startswith('STAT')), '')
            verdict = first.split()[0]
            tried[spec].append(f"{mode}:{verdict}:{el:.0f}s")
            if verdict == 'SOL':
                sel = [int(t) for t in first.split()[1:]]
                found.append((spec, sel, mode, stat)); return True
            if verdict in ('EXHAUSTED', 'TRIVIAL_UNSAT'):
                settled[spec] = verdict
            log(f"RESULT p={p} K={K} spec={spec} nP={inst[spec]['nP']} mode={mode} seed={seed} {first[:80]} {stat}")
            return False

        def lsinv(spec, mode, seed, sl, extra):
            return ((spec, mode, seed), [os.path.join(HERE, 'lsinv'), inst[spec]['file'], str(K), str(seed), '0', *extra], sl)

        rnd = 0
        while time.time() < k_deadline - 5 and not found:
            open_specs = [s for s in order if s not in settled]
            if not open_specs: break
            if rnd == 0:
                tasks = [lsinv(s, 'dfs', 0, SLICE0, ['dfs', '0']) for s in open_specs]
            else:
                sl = min(SLICE1 * 2 ** (rnd - 1), SLICEMAX); tasks = []
                for i, s in enumerate(open_specs):
                    seed = 1000 * rnd + i
                    tasks.append(lsinv(s, f'ls{25 if rnd % 2 else 5}', seed, sl, ['ls', '25' if rnd % 2 else '5']))
                    tasks.append(lsinv(s, 'dfs', 0, 2 * sl, ['dfs', '0']))
            log(f"ROUND p={p} K={K} round={rnd} tasks={len(tasks)} open={len(open_specs)} time_left={k_deadline-time.time():.0f}s")
            run_pool(tasks, k_deadline, workers, on_done)
            rnd += 1

        if found:
            spec, sel, mode, stat = found[0]
            reps = B.read_reps(inst[spec]['file'])
            pts = B.expand(p, spec, [r[:3] for r in (reps[o] for o in sel)])
            assert len(pts) == sum(reps[o][3] for o in sel), 'orbit sizes do not match the expansion'
            fn = os.path.join(outdir, f"p{p}_K{K}_{spec.replace(':', '_')}.txt")
            with open(fn, 'w') as f:
                for v in pts: f.write(f"{v[0]} {v[1]} {v[2]}\n")
            log(f"FOUND_UNVERIFIED p={p} K={K} spec={spec} mode={mode} orbits={sel} size={len(pts)} {stat} file={fn} "
                f"elapsed={time.time()-t_start:.0f}s")
            log(f"WITNESS p={p} K={K} spec={spec} size={len(pts)} " + ';'.join(f"{a} {b} {c}" for a, b, c in pts))
            results[K] = 'FOUND_UNVERIFIED'
            for K2 in Ks[ki + 1:]:
                log(f"SUMMARY p={p} K={K2} IMPLIED by the cap-{K} witness (unverified here)")
                results[K2] = 'IMPLIED_UNVERIFIED'
            log(f"SUMMARY p={p} K={K} FOUND_UNVERIFIED spec={spec} size={len(pts)} "
                f"(not checked by the driver; see the VERIFY and VERDICT lines printed by run.sh)")
            break
        ex = [s for s in order if s in settled]
        op = [s for s in order if s not in settled]
        log(f"SUMMARY p={p} K={K} NOT_FOUND within {budget:.0f}s total budget (a failed search is not evidence). "
            f"No invariant set exists for {len(ex)} groups: {' '.join(ex) or '-'}; "
            f"unresolved (timeouts) {len(op)}: {' '.join(op) or '-'}")
        results[K] = 'NOT_FOUND'
    shutil.rmtree(work, ignore_errors=True)
    log(f"DONE p={p} " + ' '.join(f"K{K}={v}" for K, v in results.items()) + f" elapsed={time.time()-t_start:.0f}s")


if __name__ == '__main__':
    main()
