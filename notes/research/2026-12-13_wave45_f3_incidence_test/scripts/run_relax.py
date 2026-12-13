"""Runner for the load-window relaxations (relax_cnf.py).

usage: python3 run_relax.py q LIST WINDOWS [timeout]
  LIST    : 'V<2' (all profiles with Vsum < 2), 'U' (U2 and U3 only) or 'sigma;a1,a2,a3,a4' items joined by '/'
  WINDOWS : e.g. '1-4,0-4,1-5,1-6,1-inf'
environment: CADICAL, DRATTRIM (binaries), WORK (scratch directory OUTSIDE the repo for CNF/DRAT files),
             DRAT=1 to produce and check DRAT proofs for UNSAT answers.
One output line per (profile, window): verdict, times, cnf sha256 prefix, (DRAT sha256 prefix, drat-trim verdict).
SAT models are decoded and re-checked by an independent line-load computation.
"""
import hashlib, os, subprocess, sys, time
from collections import Counter
from relax_cnf import build
from profiles import profiles
from plane import Plane


def sha(path, n=16):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()[:n]


def check_model(P, model, sigma, a, lo, hi):
    S = {i for i in range(P.N) if model.get(i + 1, False)}
    O = P.point((0, 1, 0))
    assert (O in S) == bool(sigma)
    pen = Counter()
    for j, on in enumerate(P.L):
        n = sum(1 for i in on if i in S)
        if O in on:
            pen[n] += 1
        else:
            assert n >= lo and (hi is None or n <= hi), (j, n)
    assert all(pen[k] == a[k - 1] for k in range(1, 5)) and sum(pen.values()) == P.q + 1, pen
    offloads = Counter(sum(1 for i in on if i in S) for j, on in enumerate(P.L) if O not in on)
    return S, offloads


def main():
    q = int(sys.argv[1])
    sel, wins = sys.argv[2], sys.argv[3]
    tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 120
    CAD, DT, W = os.environ['CADICAL'], os.environ.get('DRATTRIM'), os.environ['WORK']
    use_drat = os.environ.get('DRAT') == '1'
    pr, _ = profiles(q)
    if sel == 'V<2':
        items = [(d['sigma'], d['a'], d['s'], d['Vsum']) for d in pr if d['Vsum'] < 2]
    elif sel == 'U':
        items = [(d['sigma'], d['a'], d['s'], d['Vsum']) for d in pr if d['Vsum'] == 0]
    else:
        items = []
        for it in sel.split('/'):
            sg, aa = it.split(';')
            aa = tuple(int(t) for t in aa.split(','))
            d = next(d for d in pr if d['sigma'] == int(sg) and d['a'] == aa)
            items.append((d['sigma'], d['a'], d['s'], d['Vsum']))
    P = Plane(q)
    for (sigma, a, s, V) in items:
        for w in wins.split(','):
            lo, hi = w.split('-')
            lo = int(lo)
            hi = None if hi == 'inf' else int(hi)
            tag = 'q%d_s%d_a%s_w%d-%s' % (q, sigma, '-'.join(map(str, a)), lo, 'inf' if hi is None else hi)
            cnfp = os.path.join(W, tag + '.cnf')
            prf = os.path.join(W, tag + '.drat')
            _, cnf = build(q, sigma, a, lo, hi, P=P)
            cnf.to_file(cnfp)
            csha = sha(cnfp)
            cmd = ['nice', '-n', '19', 'timeout', str(tmo), CAD, '-q', cnfp]
            if use_drat:
                cmd += ['--no-binary', prf]
            t0 = time.time()
            r = subprocess.run(cmd, capture_output=True, text=True)
            t1 = time.time()
            st = [l for l in r.stdout.splitlines() if l.startswith('s ')]
            st = st[0] if st else 's UNKNOWN'
            head = '%d %s s=%d Vsum=%s window=[%d,%s]' % (sigma, a, s, V, lo, 'inf' if hi is None else hi)
            if st == 's SATISFIABLE':
                # CaDiCaL 3.1 sometimes prints incomplete models (also seen in W43): re-solve with the
                # pysat-bundled CaDiCaL 1.9.5 and re-check the model independently.
                from pysat.solvers import Solver
                with Solver(name='cadical195', bootstrap_with=cnf.clauses) as sv:
                    assert sv.solve()
                    model = {abs(v): v > 0 for v in sv.get_model()}
                Sset, off = check_model(P, model, sigma, a, lo, hi)
                print(head, 'SAT solve=%.1fs model-checked |S|=%d offloads=%s cnf=%s' % (
                    t1 - t0, len(Sset), dict(sorted(off.items())), csha), flush=True)
                with open(os.path.join(W, tag + '.set'), 'w') as f:
                    f.write(' '.join(map(str, sorted(Sset))) + '\n')
            elif st == 's UNSATISFIABLE':
                extra = ''
                if use_drat and DT:
                    if not os.path.exists(prf):      # refuted before any proof line was written
                        open(prf, 'w').close()
                    psha = sha(prf)
                    t2 = time.time()
                    d = subprocess.run(['nice', '-n', '19', 'timeout', str(4 * tmo), DT, cnfp, prf, '-t', str(4 * tmo)],
                                       capture_output=True, text=True)
                    t3 = time.time()
                    v = 'VERIFIED' if 's VERIFIED' in d.stdout else 'NOT-VERIFIED'
                    extra = ' drat=%s check=%.1fs drat_sha=%s' % (v, t3 - t2, psha)
                    os.remove(prf)
                print(head, 'UNSAT solve=%.1fs%s cnf=%s' % (t1 - t0, extra, csha), flush=True)
            else:
                print(head, 'UNKNOWN %ds cnf=%s' % (tmo, csha), flush=True)
            if os.path.exists(prf):
                os.remove(prf)


if __name__ == '__main__':
    main()
