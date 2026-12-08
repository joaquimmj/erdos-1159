"""Driver: for case (k, s) and a set U of P0 types (v1,v2,v3), certify for every t4 with a spectrum (t1..t4 >= 0 solving
the standard equations) and 4 t4 <= k s that no minimal S of case (k,s) has all its k-points of a type in U:
l2bbK.py (generator) + verify_l2bbK.py (exact verifier). One line per t4 in certs/<k>-<s>_<U>.txt.
usage: python3 run.py k s "v1,v2,v3;..." [t4,t4,...]   (env GL = generator time limit, default 7200 s)"""
import sys, os, subprocess, gzip, hashlib, time
D = os.path.dirname(os.path.abspath(__file__))
k, s, U = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
p, N = 13, 183
def tvecs(s):
    for t4 in range(N+1):
        for t3 in range(N+1-t4):
            r = s*(s-1) - 6*t3 - 12*t4
            if r < 0 or r % 2: continue
            t2 = r//2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
            if t1 >= 0 and t1+t2+t3+t4 == N: yield (t1, t2, t3, t4)
T4 = [t[3] for t in tvecs(s) if 4*t[3] <= k*s]
if len(sys.argv) > 4: T4 = [int(a) for a in sys.argv[4].split(',')]
tag = U.replace(',', '').replace(';', '-')
os.makedirs(f'{D}/certs', exist_ok=True)
log = open(f'{D}/certs/{k}-{s}_{tag}.txt', 'a')
for t4 in T4:
    f = f'{D}/certs/{k}-{s}_{tag}_t{t4}.json'
    t0 = time.time()
    env = dict(os.environ, P='13', KTYPES=U); env.pop('LEMMAS', None); env.pop('SCREEN', None); env.pop('FIRSTSURV', None)
    try:
        r = subprocess.run([sys.executable, '-u', f'{D}/l2bbK.py', str(k), str(s), str(t4), f, '2000000'], capture_output=True,
                           text=True, env=env, timeout=int(os.environ.get('GL', 7200)))
        g = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]
    except subprocess.TimeoutExpired:
        print(f'{k}-{s} U={U} t4={t4} TIMEOUT', file=log, flush=True); continue
    if r.returncode or not os.path.exists(f):
        print(f'{k}-{s} U={U} t4={t4} GEN-ERROR {g}', file=log, flush=True); continue
    v = subprocess.run([sys.executable, f'{D}/verify_l2bbK.py', f], capture_output=True, text=True)
    vl = v.stdout.strip().splitlines()
    ok = v.returncode == 0 and vl and vl[-1].startswith('CASE IMPOSSIBLE (k,s,t4) = (')
    data = open(f, 'rb').read(); sha = hashlib.sha256(data).hexdigest()[:16]
    with open(f + '.gz', 'wb') as fz, gzip.GzipFile(fileobj=fz, mode='wb', mtime=0, filename='') as z: z.write(data)
    os.remove(f)
    print(f'{k}-{s} U={U} t4={t4} {"IMPOSSIBLE-VERIFIED" if ok else "NOT-EXCLUDED"} cert={sha} ({time.time()-t0:.0f}s) | {g.strip()} | {vl[0] if vl else v.stderr[-200:]}', file=log, flush=True)
