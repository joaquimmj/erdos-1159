#!/usr/bin/env python3
"""Write the direct CNF (compute/xcc/dcnf.py, read-only import) of a random item, or of a random sub-item, of case (k,s)
at prime p, with the P0 type given (use a type KEPT by typeprune_explore.py).  Sub-item: additionally fix the 3 points
of S on the first `ncol` 4-secant columns mu in M (random 3-subsets of z = 1..p-1; z = 0 is forbidden); over all
C(p-1,3)^ncol choices the sub-items partition the item (W10-q17 gen_sub.py, same construction).
usage: sample_items.py p k s v1,v2,v3 seed ncol subseed > x.cnf     (ncol = 0: the item itself)
Run from the repo root."""
import sys, os, random
sys.path.insert(0, os.path.join(os.getcwd(), 'compute', 'xcc')); import dcnf
def treps(p):
    seen, r = set(), []
    for t in range(2, p):
        if t in seen: continue
        i = lambda x: pow(x, -1, p)
        seen |= {t, i(t), (1-t) % p, i((1-t) % p), t*i((t-1) % p) % p, (t-1)*i(t) % p}; r.append(t)
    return r
p, k, s = map(int, sys.argv[1:4]); ty = tuple(map(int, sys.argv[4].split(','))); seed, ncol, subseed = map(int, sys.argv[5:8])
rng = random.Random(seed); v1, v2, v3 = ty
sl = list(range(2, p)); rng.shuffle(sl)
M = sorted(sl[:k-2]); T = sorted(sl[k-2:k-3+v1]); B2 = sorted(sl[k-3+v1:k-3+v1+v2]); B3 = sorted(sl[k-3+v1+v2:])
f = lambda L: ','.join(map(str, L)) or '-'
row = [f'{v1},{v2},{v3}', f(M), f(T), f(B2), f(B3), str(rng.choice(treps(p))), f(sorted(rng.sample(range(1, p), 3)))]
c, fix, forb = dcnf.item(p, k, s, *row)
r2 = random.Random(subseed); extra = []
for m in M[:ncol]: extra += [(m, z) for z in sorted(r2.sample(range(1, p), 3))]
fix = fix + extra
X = lambda mu, z: mu*p + z + 1
pairs = lambda L: ','.join(f'{a}:{b}' for a, b in L) or '-'
body = [dcnf.cl([X(*P)]) for P in fix] + [dcnf.cl([-X(*P)]) for P in forb]
lb, ln = dcnf.line_block(p); cols = [dcnf.column_block(p, mu, c[mu]) for mu in range(p)]
n = len(body) + ln + sum(m for _, m in cols)
sys.stderr.write('ROW ' + ' '.join(row) + ' EXTRA ' + pairs(extra) + '\n')
sys.stdout.write(f"c xccl-item p={p} c={','.join(map(str, c))} fix={pairs(fix)} forb={pairs(forb)}\np cnf {p*p} {n}\n"
                 + ''.join(body) + lb + ''.join(b for b, _ in cols))
