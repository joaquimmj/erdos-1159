"""Copy of compute/c724_l2box/item.py for compute/l2box2526: runs l2bbC4.py / verify_l2bbC4.py with T4BOX=1 (root
bound c_i x_cube <= TMAX t_i at s = 24, 25, 26, README.md) and the Lemma T filter with TMAX (env, default 3).
NOTE: at s = 25, 26 TMAX < 6 is NOT proved in the repository (README.md); the verifier prints CONDITIONAL then.
One item k-s-t4: full level-1 enumeration + level 2 (l2bb.py, lemma-free: LEMMAS is removed from the environment;
for s >= 26 they are provably vacuous), then the exact verifier on the certificate file.
Prints: ITEM <k-s-t4> <STATUS> ... (STATUS: IMPOSSIBLE-VERIFIED[-IF-TMAXn: conditional on TMAX = n] | SURVIVORS | MAXX | TIMEOUT | ERROR)
and one 'SURV <k-s-t4> <i> <q:count,...>' line per level-2 LP-feasible x (q = index in the type list of l2bb.setup),
at most SURVMAX of them, plus 'SURVHASH' (sha256 of all survivor lines). env: PY, GL (gen seconds), VL (verify seconds)."""
import sys, os, subprocess, json, time, hashlib, re
it = sys.argv[1]; k, s, t4 = map(int, it.split('-'))
D = os.path.dirname(os.path.abspath(__file__)); PY = os.environ.get('PY', sys.executable)
GL, VL = int(os.environ.get('GL', 3000)), int(os.environ.get('VL', 2400)); SM = int(os.environ.get('SURVMAX', 3000))
env0 = os.environ.get('TMAX', '3'); OUT = os.environ.get('OUT', 'out')
os.makedirs(OUT, exist_ok=True); f = f'{OUT}/p13_k{k}_s{s}_t{t4}_T{env0}.json'
env = dict(os.environ, P='13'); env.pop('SCREEN', None); env.pop('FIRSTSURV', None)
env['TMAX'] = env0  # s = 24: proved (Lemma T + T4); s = 25, 26: conditional for TMAX < 6 (README.md)
env.pop('LEMMAS', None)  # lemma-free
env['T4BOX'] = '1'
t0 = time.time()
try:
    r = subprocess.run([PY, '-u', f'{D}/l2bbC4.py', str(k), str(s), str(t4), f, os.environ.get('MAXX', '400000')],
                       capture_output=True, text=True, env=env, timeout=GL)
    out = r.stdout
except subprocess.TimeoutExpired as e:
    o = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
    prog = [l for l in o.splitlines() if '...' in l][-1:] or ['']
    print(f'ITEM {it} TIMEOUT gen>{GL}s lemmas=0 tmax={env["TMAX"]} last: {prog[0].strip()}', flush=True); sys.exit()
tg = time.time() - t0
if 'abort' in out: print(f'ITEM {it} MAXX {out.strip().splitlines()[-1]} ({tg:.0f}s)', flush=True); sys.exit()
m = re.search(r'level 2: (\d+) certified infeasible, (?:\d+ unchecked \(FIRSTSURV=\d+\), )?(\d+) LP-feasible \(survivors\), (\d+) rounding', out)
if r.returncode or not m:
    print(f'ITEM {it} ERROR rc={r.returncode} {(out + r.stderr)[-300:]!r}', flush=True); sys.exit()
nc, ns, nf = map(int, m.groups())
J = json.load(open(f)); xs = J['xs']
sha = hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16]
t1 = time.time()
try:
    v = subprocess.run([PY, f'{D}/verify_l2bbC4.py', f], capture_output=True, text=True, timeout=VL, env=env)
    vl = [l for l in v.stdout.splitlines()]
    vs = ('VERIFIER-OK ' + vl[0].split(';')[-1].strip() + ' | ' + ' | '.join(vl[1:])) if v.returncode == 0 and len(vl) >= 3 else f'VERIFIER-FAILED rc={v.returncode} {v.stderr[-200:]!r}'
except subprocess.TimeoutExpired:
    vs = f'VERIFIER-TIMEOUT >{VL}s'
tv = time.time() - t1
st = 'IMPOSSIBLE-VERIFIED' + (f'-IF-TMAX{env0}' if 'CONDITIONAL ON TMAX' in vs else '') if (ns == 0 and nf == 0 and 'CASE IMPOSSIBLE (k,s,t4) = (' in vs) else ('SURVIVORS' if ns else 'KILLED-UNVERIFIED')
print(f'ITEM {it} {st} lemmas=0 tmax={env["TMAX"]} box=1 x={len(xs)} certified={nc} survivors={ns} roundfail={nf} gen={tg:.0f}s verify={tv:.0f}s cert={sha} {vs}', flush=True)
lines = [f'SURV {it} {i} ' + ','.join(f'{q}:{c}' for q, c in enumerate(e['x']) if c) for i, e in enumerate(e2 for e2 in xs if 'sol' in e2)]
for l in lines[:SM]: print(l)
print(f'SURVHASH {it} n={len(lines)} printed={min(len(lines), SM)} sha256={hashlib.sha256(chr(10).join(lines).encode()).hexdigest()[:16]}', flush=True)
