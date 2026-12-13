"""Run the variance ladder: profiles in increasing V_O = sum_{L ni O}(n_L - mu)^2.

usage: python3 ladder_run.py q vmax timeout BIN WORK [nonbreak]
  BIN: directory with cadical and drat-trim; WORK: scratch directory for CNF/proofs.
One output line per profile: sigma a s Vsum verdict times sha.
SAT models are re-checked by check.py (loads in 1..4 and the pencil profile).
"""
import sys, os, subprocess, time, hashlib
from fractions import Fraction
from profiles import profiles
from ladder_cnf import build
from check import check, read_model
from plane import Plane

q, vmax, T = int(sys.argv[1]), Fraction(sys.argv[2]), int(sys.argv[3])
BIN, WORK = sys.argv[4], sys.argv[5]
only = None
DRAT = int(os.environ.get('DRAT', '1'))
SKIP = set(os.environ.get('SKIP', '').split(';'))
AGG = os.environ.get('AGG')
lpdead = set()
if AGG:
    for l in open(AGG):
        if 'LP=infeasible' in l:
            lpdead.add(l.split(' s=')[0])
P = Plane(q)
pr, w = profiles(q)
print('# q=%d window=%s' % (q, w), flush=True)
for d in pr:
    if d['Vsum'] > vmax:
        break
    sig, a = d['sigma'], d['a']
    tag = 'q%d_s%d_a%s' % (q, sig, '-'.join(map(str, a)))
    key = '%d %s' % (sig, a)
    if key in lpdead or key in SKIP:
        continue
    _, cnf = build(q, sig, a, P=P)
    fn = os.path.join(WORK, tag + '.cnf'); prf = os.path.join(WORK, tag + '.drat'); log = os.path.join(WORK, tag + '.log')
    cnf.to_file(fn)
    sha = hashlib.sha256(open(fn, 'rb').read()).hexdigest()[:16]
    t0 = time.time()
    with open(log, 'w') as fo:
        r = subprocess.run(['nice', '-n', '19', 'timeout', str(T), os.path.join(BIN, 'cadical'), '--no-binary', fn] + ([prf] if DRAT else []), stdout=fo, stderr=subprocess.STDOUT)
    t1 = time.time()
    st = [l for l in open(log) if l.startswith('s ')]
    st = st[0].strip() if st else 's UNKNOWN'
    head = '%d %s s=%d Vsum=%s' % (sig, a, d['s'], d['Vsum'])
    if st == 's UNSATISFIABLE' and not DRAT:
        print(head, 'UNSAT solve=%.1fs (no proof check) sha=%s' % (t1 - t0, sha), flush=True)
    elif st == 's UNSATISFIABLE':
        r2 = subprocess.run(['nice', '-n', '19', 'timeout', str(3 * T), os.path.join(BIN, 'drat-trim'), fn, prf, '-t', str(3 * T)], capture_output=True, text=True)
        ok = 'VERIFIED' if 's VERIFIED' in r2.stdout else 'NOT-VERIFIED'
        t2 = time.time()
        print(head, 'UNSAT solve=%.1fs drat=%s check=%.1fs sha=%s' % (t1 - t0, ok, t2 - t1, sha), flush=True)
    elif st == 's SATISFIABLE':
        lits = read_model(log)
        try:
            S, loads = check(q, lits, sig, a)
        except AssertionError:
            # the external solver's printed model was incomplete (seen with CaDiCaL 3.1 on some
            # instances): re-solve with the pysat-bundled CaDiCaL and re-check independently
            from pysat.solvers import Solver
            with Solver(name='cadical195', bootstrap_with=cnf.clauses) as sv:
                assert sv.solve()
                lits = set(l for l in sv.get_model() if l > 0)
            S, loads = check(q, lits, sig, a)
        with open(os.path.join(WORK, tag + '.set'), 'w') as fo:
            fo.write(' '.join(str(P.pts[i]) for i in sorted(S)) + '\n')
        t = [loads.count(k) for k in range(1, 5)]
        print(head, 'SAT solve=%.1fs |S|=%d t=%s checked sha=%s' % (t1 - t0, len(S), t, sha), flush=True)
    else:
        print(head, 'UNKNOWN %ds sha=%s' % (T, sha), flush=True)
    try: os.remove(prf)
    except OSError: pass
