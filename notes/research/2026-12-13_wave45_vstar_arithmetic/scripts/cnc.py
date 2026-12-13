"""Cube-and-conquer with LRAT certificates for one pencil profile (enc2.py encoding).

usage: python3 cnc.py q sigma a1,a2,a3,a4 Tcube BIN WORK [x0] [frob] [card] [nocube] [budget=SECONDS]
  x0     : also cube on the affine points of S on x = 0
  frob   : keep one cube per Frobenius orbit (q = p^r, r > 1; memo Lemma F)
  nocube : solve the whole instance as one cube
Each cube = base CNF + unit literals, solved by CaDiCaL (--lrat), proof checked by lrat-check.
Stops at the first SAT cube (model re-checked by check.py) or when the wall budget is exceeded.
Prints one JSON line per cube and a final summary line.  Proofs are deleted after checking;
only sha256 values are kept (regenerate by re-running this script).
"""
import sys, os, subprocess, time, hashlib, json
from enc2 import Enc, frob_reduce
from check import check, read_model


def sha(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    T, BIN, WORK = int(sys.argv[4]), sys.argv[5], sys.argv[6]
    opts = sys.argv[7:]
    budget = 1e9
    for o in opts:
        if o.startswith('budget='):
            budget = float(o[7:])
    E = Enc(q, sigma, a, card='card' in opts)
    cubes = [[]] if 'nocube' in opts else E.cubes(points_x0='x0' in opts)
    if 'frob' in opts:
        cubes = frob_reduce(E, cubes)
    tag0 = 'q%d_s%d_a%s' % (q, sigma, '-'.join(map(str, a)))
    t_start = time.time()
    nun = nunk = 0
    agg = hashlib.sha256()
    verdict = None
    for ci, cube in enumerate(cubes):
        if time.time() - t_start > budget:
            verdict = 'BUDGET'
            break
        fn = os.path.join(WORK, '%s_c%d.cnf' % (tag0, ci))
        prf = fn[:-4] + '.lrat'
        log = fn[:-4] + '.log'
        cnf = E.cnf.copy()
        for u in cube:
            cnf.append([u])
        cnf.to_file(fn)
        h = sha(fn)
        t0 = time.time()
        with open(log, 'w') as fo:
            subprocess.run(['nice', '-n', '19', 'timeout', str(T), os.path.join(BIN, 'cadical'),
                            '--lrat', '--no-binary', fn, prf], stdout=fo, stderr=subprocess.STDOUT)
        t1 = time.time()
        st = [l for l in open(log) if l.startswith('s ')]
        st = st[0].strip() if st else 's UNKNOWN'
        rec = dict(cube=ci, cnf_sha=h, solve=round(t1 - t0, 2))
        if st == 's UNSATISFIABLE':
            r2 = subprocess.run(['nice', '-n', '19', os.path.join(BIN, 'lrat-check'), fn, prf],
                                capture_output=True, text=True)
            ok = 'c VERIFIED' in r2.stdout
            ph = sha(prf)
            rec.update(v='UNSAT', lrat='VERIFIED' if ok else 'FAILED', check=round(time.time() - t1, 2),
                       proof_sha=ph, proof_mb=round(os.path.getsize(prf) / 1e6, 1))
            agg.update((h + ph).encode())
            nun += ok
            if not ok:
                nunk += 1
        elif st == 's SATISFIABLE':
            lits = read_model(log)
            S, loads = check(q, lits, sigma, a)
            rec.update(v='SAT', size=len(S), t=[loads.count(k) for k in range(1, 5)],
                       set=sorted(E.P.pts[i] for i in S))
            verdict = 'SAT'
        else:
            rec.update(v='UNKNOWN')
            nunk += 1
        for f in (prf, fn):
            try:
                os.remove(f)
            except OSError:
                pass
        print(json.dumps(rec), flush=True)
        if verdict == 'SAT':
            break
    if verdict is None:
        verdict = 'UNSAT-LRAT' if nun == len(cubes) else 'OPEN'
    print(json.dumps(dict(summary=tag0, verdict=verdict, cubes=len(cubes), unsat_verified=nun,
                          unknown=nunk, wall=round(time.time() - t_start, 1),
                          agg_sha=agg.hexdigest() if verdict == 'UNSAT-LRAT' else None)), flush=True)


if __name__ == '__main__':
    main()
