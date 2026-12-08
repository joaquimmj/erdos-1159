#!/usr/bin/env python3
"""SAT large-neighbourhood repair of near-miss sets: fix all points outside a random free region to their near-miss
value, solve the cap-4 blocking CNF (src/gen_cnf.py 13 4) with kissat. A model is checked with src/verify.py.
usage: python3 lns.py NEARMISS_FILE(S, '#END'-separated ok) NFREE TIMEOUT ITERS SEED OUTDIR"""
import sys, os, random, subprocess, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '../..'))
sys.path.insert(0, os.path.join(REPO, 'src'))
from gen_cnf import plane, norm
KISSAT = os.environ.get('KISSAT', '/tmp/claude-0/s/946365155113/scratchpad/kissat/build/kissat')
p = 13
pts = plane(p)[0]
idx = {P: i for i, P in enumerate(pts)}
lines = [[i for i, P in enumerate(pts) if sum(a*b for a, b in zip(L, P)) % p == 0] for L in pts]
thr = [[li for li, L in enumerate(lines) if i in L] for i in range(len(pts))]
def readsets(fn):
    sets, cur = [], []
    for l in open(fn):
        l = l.strip()
        if l.startswith('#END') or (l.startswith('# near') and cur):
            if cur: sets.append(cur); cur = []
            continue
        if l and not l.startswith('#'): cur.append(idx[norm(list(map(int, l.split())), p)])
    if cur: sets.append(cur)
    return sets
base = open(os.environ.get('BASE', '/tmp/claude-0/s/946365155113/scratchpad/base.cnf')).read().split('\n')
hdr = next(i for i, l in enumerate(base) if l.startswith('p cnf'))
nv, nc = map(int, base[hdr].split()[2:4]); body = '\n'.join(l for l in base[hdr+1:] if l and not l.startswith('c'))
def solve(S, free, TO, OUT):
    units = [(i + 1) if i in S else -(i + 1) for i in range(len(pts)) if i not in free]
    w = tempfile.mkdtemp(dir=OUT); fn = os.path.join(w, 'c.cnf')
    with open(fn, 'w') as f:
        f.write(f'p cnf {nv} {nc + len(units)}\n{body}\n'); f.write(''.join(f'{u} 0\n' for u in units))
    r = subprocess.run(['timeout', str(TO), KISSAT, '-q', fn], capture_output=True, text=True).stdout
    subprocess.run(['rm', '-rf', w])
    st = next((l for l in r.split('\n') if l.startswith('s ')), 's TIMEOUT')
    if st == 's SATISFIABLE':
        true = set()
        for l in r.split('\n'):
            if l.startswith('v '): true.update(int(x) for x in l.split()[1:] if int(x) > 0)
        return st, [i for i in range(len(pts)) if i + 1 in true]
    return st, None
if __name__ == '__main__':
    files, NF, TO, IT, seed, OUT = sys.argv[1].split(','), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    os.makedirs(OUT, exist_ok=True); rng = random.Random(seed)
    sets = [s for f in files for s in readsets(f)]
    log = open(os.path.join(OUT, f'lns_{seed}.tsv'), 'a')
    for it in range(IT):
        S = set(rng.choice(sets))
        cnt = [sum(1 for i in L if i in S) for L in lines]
        bad = [li for li in range(len(lines)) if cnt[li] == 0 or cnt[li] > 4]
        free = set()
        for li in bad: free.update(lines[li])
        mode = rng.random()
        if mode < 0.5:   # grow region by lines through free S-points / random lines
            order = list(range(len(pts))); rng.shuffle(order)
            for i in order:
                if len(free) >= NF: break
                free.add(i)
        else:            # random lines until NF
            while len(free) < NF:
                free.update(lines[rng.randrange(len(lines))])
        a = time.time(); st, M = solve(S, free, TO, OUT)
        log.write(f'{it}\t{len(S)}\t{len(bad)}\t{len(free)}\t{mode<0.5}\t{st}\t{time.time()-a:.1f}\n'); log.flush()
        if M is not None:
            fn = os.path.join(OUT, f'MODEL_lns_{seed}_{it}.txt')
            with open(fn, 'w') as f:
                f.write('# PG(2,13) model from lns.py\n'); f.writelines(' '.join(map(str, pts[i])) + '\n' for i in M)
            print('MODEL', fn, subprocess.run([sys.executable, os.path.join(REPO, 'src/verify.py'), fn, '13', '4'], capture_output=True, text=True).stdout, flush=True)
