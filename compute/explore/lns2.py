#!/usr/bin/env python3
"""SAT large-neighbourhood descent for cap-4 blocking sets of PG(2,13).
State: a set S with cost = #(lines missing S) + sum (|L cap S|-4)^+ . Step: choose a free region F (points of violated
lines + random lines), keep S outside F, ask kissat for S' on F with relaxed cost <= target (target = cost-1 with prob
PDOWN, else cost, forcing a change). Relaxation vars r_L: line L may miss S or meet it in 5 points (cost 1 each).
Cost-0 states are written out and checked with src/verify.py.
usage: python3 lns2.py NEARMISS_FILES(,-sep) NFREE TIMEOUT SECONDS SEED OUTDIR [SMIN SMAX]"""
import sys, os, random, subprocess, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '../..'))
sys.path.insert(0, D)
import lns
KISSAT = lns.KISSAT; pts, lines = lns.pts, lns.lines; N = len(pts)
def cost_of(S):
    c = 0
    for L in lines:
        n = sum(1 for i in L if i in S); c += (n == 0) + max(0, n - 4)
    return c
class CNF:
    def __init__(s): s.n = 0; s.cl = []
    def new(s): s.n += 1; return s.n
    def atmost(s, lits, k):   # sequential counter, returns nothing; k >= 0
        if k >= len(lits): return
        if k == 0:
            for l in lits: s.cl.append([-l])
            return
        R = [[s.new() for _ in range(k)] for _ in lits]   # R[i][j] <-> sum(lits[:i+1]) >= j+1
        for i, l in enumerate(lits):
            s.cl.append([-l, R[i][0]])
            if i:
                for j in range(k): s.cl.append([-R[i-1][j], R[i][j]])
                for j in range(1, k): s.cl.append([-l, -R[i-1][j-1], R[i][j]])
                s.cl.append([-l, -R[i-1][k-1]])
    def atmost_cond(s, lits, k, cond):  # cond false -> at most k ; returns via adding cond to the overflow clause
        if k >= len(lits): return
        if k < 0: s.cl.append([cond]); return
        if k == 0:
            for l in lits: s.cl.append([-l, cond])
            return
        R = [[s.new() for _ in range(k)] for _ in lits]
        for i, l in enumerate(lits):
            s.cl.append([-l, R[i][0]])
            if i:
                for j in range(k): s.cl.append([-R[i-1][j], R[i][j]])
                for j in range(1, k): s.cl.append([-l, -R[i-1][j-1], R[i][j]])
                s.cl.append([-l, -R[i-1][k-1], cond])
def step(S, free, target, force, TO, OUT, smin, smax):
    c = CNF(); var = {i: c.new() for i in free}
    rl = []
    for L in lines:
        F = [var[i] for i in L if i in free]; f = sum(1 for i in L if i in S and i not in free)
        if not F:
            continue   # fixed line: its cost is a constant (must be 0 because violated lines are inside F)
        r = c.new(); rl.append(r)
        if f == 0: c.cl.append([r] + F)              # blocked unless relaxed
        c.atmost(F, 5 - f)                            # never more than 5
        c.atmost_cond(F, 4 - f, r)                    # more than 4 only if relaxed
    c.atmost(rl, target)
    fixedS = sum(1 for i in S if i not in free); allv = list(var.values())
    if smax is not None: c.atmost(allv, smax - fixedS)
    if smin is not None: c.atmost([-v for v in allv], len(allv) - (smin - fixedS))
    if force:
        cur = [var[i] for i in free if i in S]
        if cur: c.cl.append([-v for v in cur])        # remove at least one current point of the region
    w = tempfile.mkdtemp(dir=OUT); fn = os.path.join(w, 'c.cnf')
    with open(fn, 'w') as fh:
        fh.write(f'p cnf {c.n} {len(c.cl)}\n'); fh.write(''.join(' '.join(map(str, cl)) + ' 0\n' for cl in c.cl))
    r = subprocess.run(['timeout', str(TO), KISSAT, '-q', f'--seed={random.randrange(10**6)}', fn], capture_output=True, text=True).stdout
    subprocess.run(['rm', '-rf', w])
    st = next((l for l in r.split('\n') if l.startswith('s ')), 's TIMEOUT')
    if st != 's SATISFIABLE': return st, None
    true = set()
    for l in r.split('\n'):
        if l.startswith('v '): true.update(int(x) for x in l.split()[1:] if int(x) > 0)
    return st, {i for i in S if i not in free} | {i for i in free if var[i] in true}
if __name__ == '__main__':
    a = sys.argv[1:]
    files, NF, TO, SECS, seed, OUT = a[0].split(','), int(a[1]), float(a[2]), float(a[3]), int(a[4]), a[5]
    smin = int(a[6]) if len(a) > 6 else None; smax = int(a[7]) if len(a) > 7 else None
    random.seed(seed); os.makedirs(OUT, exist_ok=True)
    pool = [set(s) for f in files for s in lns.readsets(f)]
    mc = min(cost_of(S) for S in pool); pool = [S for S in pool if cost_of(S) == mc]; print("pool", len(pool), "cost", mc, flush=True)
    log = open(os.path.join(OUT, f'lns2_{seed}.tsv'), 'a'); t0 = time.time()
    PDOWN = 0.5; chain = 0
    while time.time() - t0 < SECS:
        S = random.choice(pool); cst = cost_of(S); chain += 1; stall = 0; bestc = cst
        while stall < 40 and time.time() - t0 < SECS:
            cnt = [sum(1 for i in L if i in S) for L in lines]
            free = set()
            for li in range(N):
                if cnt[li] == 0 or cnt[li] > 4: free.update(lines[li])
            nf = random.randint(NF - 15, NF + 5)
            while len(free) < nf:
                if random.random() < 0.5: free.update(lines[random.randrange(N)])
                else: free.add(random.randrange(N))
            down = random.random() < PDOWN
            st, S2 = step(S, free, cst - 1 if down else cst, not down, TO, OUT, smin, smax)
            if S2 is not None:
                c2 = cost_of(S2)
                assert c2 <= (cst - 1 if down else cst), (c2, cst)
                S = S2; cst = c2
                if c2 < bestc: bestc = c2; stall = 0
                else: stall += 1
            else: stall += 1
            log.write(f'{chain}\t{len(S)}\t{cst}\t{len(free)}\t{int(down)}\t{st}\n'); log.flush()
            if cst <= 3:
                with open(os.path.join(OUT, f'nm_lns2_{seed}.txt'), 'a') as fh:
                    fh.write(f'# near miss: cost {cst} size {len(S)} lns2\n' + ''.join(' '.join(map(str, pts[i])) + '\n' for i in sorted(S)) + '#END\n')
            if cst == 0:
                fn = os.path.join(OUT, f'MODEL_lns2_{seed}_{int(time.time())}.txt')
                with open(fn, 'w') as fh: fh.write('# PG(2,13) model from lns2.py\n' + ''.join(' '.join(map(str, pts[i])) + '\n' for i in sorted(S)))
                print('MODEL', fn, subprocess.run([sys.executable, os.path.join(REPO, 'src/verify.py'), fn, '13', '4'], capture_output=True, text=True).stdout, flush=True)
                break
