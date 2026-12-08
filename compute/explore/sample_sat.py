#!/usr/bin/env python3
"""Random-item SAT sampling of the all-t4 pencil split (../probe_allt4). Looks for models (constructive search).
usage: python3 sample_sat.py CASES(e.g. 6-25,7-27) NJOBS TIMEOUT SEED OUTDIR
Each SAT model is decoded and checked with src/verify.py."""
import sys, os, random, subprocess, itertools, time, tempfile
from multiprocessing import Pool
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '../..'))
PR = os.path.join(REPO, 'compute/probe_allt4')
KISSAT = os.environ.get('KISSAT', '/tmp/claude-0/s/946365155113/scratchpad/kissat/build/kissat')
sys.path.insert(0, os.path.join(REPO, 'src'))
from gen_cube import plane
Zs = list(itertools.combinations(range(1, 13), 3))
def types(k, s):
    out = []
    for v3 in range(15):
        for v2 in range(15):
            v1 = 14 - k - v2 - v3
            if v2 + 2 * v3 == s - 1 - 3 * k and v1 >= 1: out.append((v1, v2, v3))
    return out
_cache = {}
def reps(k, ty):
    key = (k, ty)
    if key not in _cache:
        fn = os.path.join(D, 'reps', f'{k}_{ty[0]}_{ty[1]}_{ty[2]}.txt')
        if not os.path.exists(fn):
            os.makedirs(os.path.dirname(fn), exist_ok=True)
            r = subprocess.run([sys.executable, os.path.join(PR, 'pencilreps826.py'), str(k - 2), str(ty[0] - 1), str(ty[1]), str(ty[2])],
                               capture_output=True, text=True, check=True).stdout
            open(fn, 'w').write(r)
        _cache[key] = [l for l in open(fn).read().split('\n') if l.strip()]
    return _cache[key]
def one(arg):
    k, s, ty, rep, t, Z, TO, OUT = arg
    M, T, B2, B3 = rep.split()
    w = tempfile.mkdtemp(dir=OUT); cnf = os.path.join(w, 'c.cnf')
    with open(cnf, 'w') as f:
        subprocess.run([sys.executable, os.path.join(PR, 'gen826all.py'), '13', str(k), str(s), '--p0type', ','.join(map(str, ty)),
                        '--l1', str(t), '--l2', ','.join(map(str, Z)), '--p0', M, '--pencil', f'{M};{T};{B2};{B3}'], stdout=f, check=True)
    a = time.time()
    r = subprocess.run(['timeout', str(TO), KISSAT, '-q'] + os.environ.get('KOPTS', '').split() + [cnf], capture_output=True, text=True)
    dt = time.time() - a
    st = next((l for l in r.stdout.split('\n') if l.startswith('s ')), 's TIMEOUT')
    tag = f'{k}-{s}\t{",".join(map(str,ty))}\t{M};{T};{B2};{B3}\t{t}\t{",".join(map(str,Z))}'
    if 'SATISFIABLE' in st and 'UN' not in st:
        true = set()
        for l in r.stdout.split('\n'):
            if l.startswith('v '): true.update(int(x) for x in l.split()[1:] if int(x) > 0)
        pts, _, _ = plane(13)
        fn = os.path.join(OUT, f'MODEL_{k}_{s}_{int(time.time())}_{os.getpid()}.txt')
        with open(fn, 'w') as f:
            f.write(f'# PG(2,13) model from sample_sat.py item {tag}\n')
            for j, P in enumerate(pts):
                if j + 1 in true: f.write(' '.join(map(str, P)) + '\n')
        v = subprocess.run([sys.executable, os.path.join(REPO, 'src/verify.py'), fn, '13', '4'], capture_output=True, text=True).stdout
        st += ' ' + fn + ' ' + v.replace('\n', ' ')
    subprocess.run(['rm', '-rf', w])
    return f'{tag}\t{st}\t{dt:.0f}'
if __name__ == '__main__':
    cases = [tuple(map(int, c.split('-'))) for c in sys.argv[1].split(',')]
    NJ, TO, seed, OUT = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    os.makedirs(OUT, exist_ok=True); rng = random.Random(seed)
    pool_items = []
    for k, s in cases:
        for ty in types(k, s): pool_items.append((k, s, ty, len(reps(k, ty))))
    tot = sum(x[3] for x in pool_items)
    def gen():
        while True:
            if os.environ.get('UNIFORM_CASE'):   # case uniformly, then item uniformly within the case
                kc, sc = rng.choice(cases); sub = [it for it in pool_items if it[:2] == (kc, sc)]
            else: sub = pool_items
            x = rng.randrange(sum(it[3] for it in sub))
            for k, s, ty, n in sub:
                if x < n: break
                x -= n
            yield (k, s, ty, reps(k, ty)[x], rng.choice((2, 3, 4)), rng.choice(Zs), TO, OUT)
    log = open(os.path.join(OUT, f'log_{seed}.tsv'), 'a')
    with Pool(NJ) as P:
        for res in P.imap_unordered(one, gen()):
            log.write(res + '\n'); log.flush()
            if 'MODEL' in res: print(res, flush=True)
