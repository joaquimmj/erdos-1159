#!/usr/bin/env python3
"""Solve one CNF with CaDiCaL and check an UNSAT verdict with TWO pinned LRAT checkers reading the same proof stream.
Adapted from notes/research/2026-12-13_wave61_exact_c17_c19/scripts/certify.py; nothing is archived.

    cadical --lrat CNF FIFO1 ; tee FIFO2 >(sha256sum) < FIFO1 | lrat-check-strict CNF
                               lrat-trim --rup -S --no-trim -q CNF FIFO2

The proof never touches the disk (FIFOs), so disk use is the CNF plus small logs whatever the proof size.
Verdict UNSAT-CERTIFIED only if: cadical exit 20 with 's UNSATISFIABLE'; lrat-check-strict exit 0, exactly one line
'c VERIFIED' and no line containing NOT VERIFIED / FAILED / ERROR / WARNING / STRICT; lrat-trim exit 20 with
's VERIFIED'.  SAT: the solver's 'v' lines are written to MODEL_OUT; the caller expands and verifies them.
usage: solve.py CNF LIMIT_S MODEL_OUT      env CADICAL, LRAT (lrat-check-strict), TRIM (lrat-trim)
prints one JSON line.
"""
import os, sys, subprocess, tempfile, time, json, shutil

CAD, LRAT, TRIM = os.environ['CADICAL'], os.environ['LRAT'], os.environ['TRIM']

def main():
    cnf, limit, mout = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tmp = tempfile.mkdtemp(prefix='c17inv')
    f1, f2 = os.path.join(tmp, 'p1'), os.path.join(tmp, 'p2')
    os.mkfifo(f1); os.mkfifo(f2)
    shaf = os.path.join(tmp, 'proof.sha')
    slog, tlog = os.path.join(tmp, 'strict.log'), os.path.join(tmp, 'trim.log')
    t0 = time.time()
    trim = subprocess.Popen(f'"{TRIM}" --rup -S --no-trim -q "{cnf}" "{f2}" > "{tlog}" 2>&1; echo $? > "{tlog}.rc"',
                            shell=True, executable='/bin/bash')
    reader = subprocess.Popen(
        f'tee "{f2}" >(sha256sum > "{shaf}") < "{f1}" | "{LRAT}" "{cnf}" > "{slog}" 2>&1; '
        f'echo ${{PIPESTATUS[1]}} > "{slog}.rc"', shell=True, executable='/bin/bash')
    with open(mout, 'w') as mo:
        try:
            r = subprocess.run([CAD, '-q', '-t', str(limit), '--lrat=true', '--binary=false', cnf, f1],
                               stdout=mo, stderr=subprocess.STDOUT, timeout=limit + 300)
            rc = r.returncode
        except subprocess.TimeoutExpired:
            rc = -9
    solve_s = round(time.time() - t0, 1)
    # if cadical died before opening the proof FIFO, unblock the reader (it waits in open())
    try:
        fd = os.open(f1, os.O_WRONLY | os.O_NONBLOCK); os.close(fd)
    except OSError:
        pass
    for p in (reader, trim):
        try:
            p.wait(timeout=3600)
        except subprocess.TimeoutExpired:
            p.kill(); p.wait()
    for _ in range(600):   # sha256sum runs in a process substitution
        if os.path.exists(shaf) and os.path.getsize(shaf) > 0: break
        time.sleep(0.5)
    out = open(mout).read().splitlines()
    st = next((x[2:].strip() for x in out if x.startswith('s ')), 'UNKNOWN')
    res = dict(status=st, cadical_rc=rc, solve_s=solve_s)
    psha = open(shaf).read().split()[0] if os.path.exists(shaf) and os.path.getsize(shaf) > 0 else None
    if st == 'UNSATISFIABLE':
        sl = open(slog).read().splitlines(); src = int((open(slog + '.rc').read().strip() or 99))
        tl = open(tlog).read().splitlines(); trc = int((open(tlog + '.rc').read().strip() or 99))
        bad = [x for x in sl if any(w in x for w in ('NOT VERIFIED', 'FAILED', 'ERROR', 'WARNING', 'STRICT'))]
        strict_ok = src == 0 and sum(1 for x in sl if x.strip() == 'c VERIFIED') == 1 and not bad
        trim_ok = trc == 20 and any(x.strip() == 's VERIFIED' for x in tl)
        added = next((x.strip() for x in sl if 'Added clauses' in x), '')
        res.update(strict_rc=src, strict_ok=strict_ok, strict_counts=added, trim_rc=trc, trim_ok=trim_ok,
                   proof_sha256=psha,
                   verdict='UNSAT-CERTIFIED' if (strict_ok and trim_ok and rc == 20) else 'CHECK-FAIL')
        if not (strict_ok and trim_ok):
            res['strict_tail'] = sl[-3:]; res['trim_tail'] = tl[-3:]
    elif st == 'SATISFIABLE':
        res['verdict'] = 'SAT-UNVERIFIED' if rc == 10 else 'SAT-BAD-RC'
    else:
        res['verdict'] = 'UNKNOWN'
    res['check_s'] = round(time.time() - t0, 1)
    shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(res), flush=True)

if __name__ == '__main__':
    main()
