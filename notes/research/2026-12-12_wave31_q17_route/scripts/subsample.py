#!/usr/bin/env python3
"""Sub-item sampling of xccl search cost (search only, LRAT stream discarded) for random items of case (k,s), type ty.
For each item seed: build the item once (compute/xcc/dcnf.py blocks), then for each subseed fix 3 random points of S on
each of the first ncol 4-secant columns of M and run xccl (cap seconds).  Prints one line per run.
usage (repo root): XCCL=<bin> subsample.py p k s v1,v2,v3 seeds ncol nsub cap      e.g. 17 8 33 6,0,4 1,2 2 4 60"""
import sys, os, random, subprocess, time, tempfile, re
sys.path.insert(0, os.path.join(os.getcwd(), 'compute', 'xcc')); import dcnf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
p, k, s = map(int, sys.argv[1:4]); ty = tuple(map(int, sys.argv[4].split(',')))
seeds = [int(x) for x in sys.argv[5].split(',')]; ncol, nsub, cap = int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8])
def treps(p):
    seen, r = set(), []
    for t in range(2, p):
        if t in seen: continue
        i = lambda x: pow(x, -1, p)
        seen |= {t, i(t), (1-t) % p, i((1-t) % p), t*i((t-1) % p) % p, (t-1)*i(t) % p}; r.append(t)
    return r
lb, ln = dcnf.line_block(p)
X = lambda mu, z: mu*p + z + 1
pairs = lambda L: ','.join(f'{a}:{b}' for a, b in L) or '-'
fd, path = tempfile.mkstemp(suffix='.cnf', dir=os.environ.get('TMPDIR', '.')); os.close(fd)
for seed in seeds:
    rng = random.Random(seed); v1, v2, v3 = ty
    sl = list(range(2, p)); rng.shuffle(sl)
    M = sorted(sl[:k-2]); T = sorted(sl[k-2:k-3+v1]); B2 = sorted(sl[k-3+v1:k-3+v1+v2]); B3 = sorted(sl[k-3+v1+v2:])
    f = lambda L: ','.join(map(str, L)) or '-'
    row = [f'{v1},{v2},{v3}', f(M), f(T), f(B2), f(B3), str(rng.choice(treps(p))), f(sorted(rng.sample(range(1, p), 3)))]
    c, fix0, forb = dcnf.item(p, k, s, *row)
    cols = [dcnf.column_block(p, mu, c[mu]) for mu in range(p)]; colt = ''.join(b for b, _ in cols); coln = sum(m for _, m in cols)
    for sub in range(1, nsub+1):
        r2 = random.Random(sub); extra = []
        for m in M[:ncol]: extra += [(m, z) for z in sorted(r2.sample(range(1, p), 3))]
        fix = fix0 + extra
        body = [dcnf.cl([X(*P)]) for P in fix] + [dcnf.cl([-X(*P)]) for P in forb]
        with open(path, 'w') as fh:
            fh.write(f"c xccl-item p={p} c={','.join(map(str, c))} fix={pairs(fix)} forb={pairs(forb)}\np cnf {p*p} {len(body)+ln+coln}\n"
                     + ''.join(body) + lb + colt)
        t0 = time.time()
        try:
            r = subprocess.run(['nice', '-n', '19', os.environ['XCCL'], path], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, timeout=cap); rc = r.returncode; err = r.stderr
        except subprocess.TimeoutExpired as e:
            rc = 'TO'; err = ''
        w = time.time() - t0
        sn = re.search(r'search-nodes=(\d+)', err)
        print(f'{p} {k}-{s} {sys.argv[4]} seed={seed} ncol={ncol} sub={sub} rc={rc} wall={w:.2f} search-nodes={sn.group(1) if sn else "-"}', flush=True)
os.remove(path)
