"""(W51 copy of W48-v8-close cnc3.py; only change: the empty-clause acceptance rule of W48-b0-p11.)
Finer cube-and-conquer with LRAT certificates for one pencil profile (enc2.py encoding, W45).

usage: python3 cnc3.py q sigma a1,a2,a3,a4 Tcube BIN WORK [opts...]
  verts=c1,c2,...  : cube on the affine points of S on the vertical lines x = c1, x = c2, ...
                     (0 and 1 allowed; the known symmetry-breaking points are taken into account)
  frob             : keep one cube per Frobenius orbit (q = p^r, r > 1; W45 Lemma F)
  part=i/n         : process only cubes with index = i (mod n)   (parallel runs)
  only=i,j,...     : process only these cube indices
  keep=MB          : keep LRAT proofs up to MB megabytes (gzip) in WORK/keep, else delete
  budget=SECONDS   : stop after this wall time
Cube = (placement of the remaining load multiset on the lines x = c, c != 0,1) x (choice of the
affine points of S on each listed vertical).  The list is exhaustive by construction: on a pencil
line of load k the number of affine points of S is k - sigma (O = (0:1:0) is the only
non-affine point of a vertical line).  Each cube = base CNF + unit literals, solved by CaDiCaL
(--lrat --no-binary), proof checked by lrat-check.  One JSON line per cube + a summary line.
"""
import sys, os, subprocess, time, hashlib, json, itertools, gzip, shutil
from enc2 import Enc, frob_reduce
from check import check, read_model


def sha(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def vertical_cubes(E, verts):
    """All cubes: load placements x point choices on the vertical lines x = c, c in verts."""
    P, F, q = E.P, E.P.F, E.q
    free = [j for j in E.pencil if j not in E.fixed]
    rest = list(E.loads[3:])
    out = []
    for pl in sorted(set(itertools.permutations(rest))):
        load = dict(E.fixed)
        load.update(zip(free, pl))
        base = [E.e[(j, k)] for j, k in zip(free, pl)]
        choices = []
        for c in verts:
            j = E.x0 if c == 0 else (E.x1 if c == 1 else P.line_of((1, 0, F.neg[c])))
            known = []
            if c == 0 and E.loads[0] - E.sigma >= 2:
                known = [P.point((0, 0, 1)), P.point((0, 1, 1))]
            if c == 1 and E.loads[1] - E.sigma >= 1:
                known = [P.point((1, 0, 1))]
            aff = [i for i in P.L[j] if i != E.O and i not in known]
            need = load[j] - E.sigma - len(known)
            opts = []
            for T in itertools.combinations(aff, need):
                Ts = set(T)
                opts.append([(i + 1) if i in Ts else -(i + 1) for i in aff])
            choices.append(opts)
        for combo in itertools.product(*choices):
            out.append(base + [u for part in combo for u in part])
    return out


def main():
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    T, BIN, WORK = int(sys.argv[4]), sys.argv[5], sys.argv[6]
    opts = sys.argv[7:]
    budget, verts, part, only, keep = 1e9, [], None, None, 0.0
    for o in opts:
        if o.startswith('budget='):
            budget = float(o[7:])
        if o.startswith('verts='):
            verts = [int(t) for t in o[6:].split(',')]
        if o.startswith('part='):
            part = tuple(int(t) for t in o[5:].split('/'))
        if o.startswith('only='):
            only = set(int(t) for t in o[5:].split(','))
        if o.startswith('keep='):
            keep = float(o[5:])
    E = Enc(q, sigma, a)
    cubes = vertical_cubes(E, verts)
    n_raw = len(cubes)
    if 'frob' in opts:
        cubes = frob_reduce(E, cubes)
    tag0 = 'q%d_s%d_a%s_v%s' % (q, sigma, '-'.join(map(str, a)), '-'.join(map(str, verts)) or 'none')
    print(json.dumps(dict(header=tag0, raw_cubes=n_raw, cubes=len(cubes),
                          base_sha=hashlib.sha256(str(E.cnf.clauses).encode()).hexdigest())), flush=True)
    os.makedirs(os.path.join(WORK, 'keep'), exist_ok=True)
    t_start = time.time()
    nun = nunk = ndone = 0
    verdict = None
    for ci, cube in enumerate(cubes):
        if part and ci % part[1] != part[0]:
            continue
        if only is not None and ci not in only:
            continue
        if time.time() - t_start > budget:
            verdict = 'BUDGET'
            break
        ndone += 1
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
            with open(prf) as fp:   # W51: also require an addition step deriving the empty clause
                empty = any(len(t) > 2 and t[1] == '0' and t[0] != 'd' for t in map(str.split, fp))
            ok = 'c VERIFIED' in r2.stdout and 'NOT' not in r2.stdout and empty
            ph = sha(prf)
            mb = os.path.getsize(prf) / 1e6
            rec.update(v='UNSAT', lrat='VERIFIED' if ok else 'FAILED', check=round(time.time() - t1, 2),
                       proof_sha=ph, proof_mb=round(mb, 1))
            if mb <= keep:
                with open(prf, 'rb') as fi, gzip.open(os.path.join(WORK, 'keep', os.path.basename(prf) + '.gz'), 'wb') as fo:
                    shutil.copyfileobj(fi, fo)
                rec['kept'] = True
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
        verdict = 'UNSAT-LRAT(part)' if nun == ndone else 'OPEN'
    print(json.dumps(dict(summary=tag0, part=part, verdict=verdict, cubes_total=len(cubes), done=ndone,
                          unsat_verified=nun, unknown=nunk, wall=round(time.time() - t_start, 1))), flush=True)


if __name__ == '__main__':
    main()
