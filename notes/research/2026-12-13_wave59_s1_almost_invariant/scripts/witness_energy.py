#!/usr/bin/env python3
"""Torus energy of stored prime witnesses.

For a point set S of PG(2,p) and a cyclic subgroup H of the coordinate split torus T = {diag(x,y,1)},
E_H(S) = mean_{h in H} |S cap hS| / |S|.  Facts (memo, Lemma 1): with d_1(S,H) = min |S symdiff S'| over
H-invariant S',  |S|(1 - E_H) <= d_1(S,H) <= 4|S|(1 - E_H).
For each witness: p, max load C, |S|, |Stab(S) cap T|, and for the thresholds |H| >= sqrt(p), |H| >= (p-1)/4,
|H| = p - 1: the largest E_H and the implied lower bound |S|(1 - E_H)/p on d_1/p.  Baselines: the same set
after two random projectivities (a random torus), and a random set of the same size.
Usage: python3 witness_energy.py pmax file1 file2 ...   (files: one point 'x y z' per line, '#' comments)
"""
import sys, re, math, random
import numpy as np

def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))

def prim_root(p):
    fac = [d for d in range(2, p) if (p - 1) % d == 0 and isprime(d)]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in fac))

def norm(P, p):
    x, y, z = [c % p for c in P]
    if z: i = pow(z, p - 2, p); return (x * i % p, y * i % p, 1)
    if x: i = pow(x, p - 2, p); return (1, y * i % p, 0)
    return (0, 1, 0)

def idx(P, p):
    x, y, z = P
    return x * p + y if z else (p * p + y if x else p * p + p)

def loads(S, p):
    xs = np.zeros(p * p + p + 1, dtype=bool)
    for P in S: xs[idx(P, p)] = True
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(1, y, 0) for y in range(p)] + [(0, 1, 0)]
    A = np.array(pts)
    L = []
    for (u, v, w) in pts:
        on = (A[:, 0] * u + A[:, 1] * v + A[:, 2] * w) % p == 0
        L.append(int(xs[on].sum()))
    return np.array(L)

def energies(S, p, g):
    n = p - 1
    S = [norm(P, p) for P in S]
    mem = np.zeros(p * p + p + 1, dtype=bool)
    for P in S: mem[idx(P, p)] = True
    pw = np.array([pow(g, k, p) for k in range(n)])
    A = np.array(S)
    tor = A[(A[:, 2] == 1)]; inf = A[(A[:, 2] == 0) & (A[:, 0] == 1)]; v = A[(A[:, 2] == 0) & (A[:, 0] == 0)]
    O = np.zeros((n, n), dtype=np.int64)
    for x in range(n):
        for y in range(n):
            gx, gy = pw[x], pw[y]
            c = mem[(tor[:, 0] * gx % p) * p + tor[:, 1] * gy % p].sum()
            if len(inf):
                c += mem[p * p + inf[:, 1] * pw[(y - x) % n] % p].sum()
            c += len(v)
            O[x, y] = c
    N = len(S)
    res = {'stab': int((O == N).sum())}
    best = {}
    seen = set()
    for x in range(n):
        for y in range(n):
            m = n // math.gcd(math.gcd(x, y), n)
            key = None
            ks = np.arange(m)
            E = O[(ks * x) % n, (ks * y) % n].mean() / N
            for thr, name in ((math.sqrt(p), 'sqrt'), ((p - 1) / 4, 'quarter'), (p - 1, 'full')):
                if m >= thr - 1e-9 and E > best.get(name, (-1,))[0]:
                    best[name] = (E, m, x, y)
    res.update(best)
    return res

def random_proj(S, p, rng):
    while True:
        M = [[rng.randrange(p) for _ in range(3)] for _ in range(3)]
        det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % p
        if det: break
    return [norm(tuple(sum(M[i][j] * P[j] for j in range(3)) for i in range(3)), p) for P in S]

def main():
    pmax = int(sys.argv[1]); rng = random.Random(1)
    print('file p C |S| |Stab cap T| | best E_H (|H|) and |S|(1-E)/p for |H|>=sqrt p ; >=(p-1)/4 ; =p-1 | '
          'random-torus best E (sqrt,quarter,full) | random-set best E (sqrt)')
    for f in sys.argv[2:]:
        m = re.search(r'(?:^|[^0-9a-zA-Z])[pq]_?(\d+)', f.split('/')[-1]) or re.search(r'PG(\d+)', f.split('/')[-1])
        if not m: continue
        p = int(m.group(1))
        if not isprime(p) or p > pmax: continue
        S = []
        for line in open(f):
            if line.startswith('#'): continue
            t = line.split()
            if len(t) == 3 and all(re.fullmatch(r'-?\d+', z) for z in t):
                S.append(norm(tuple(int(z) for z in t), p))
        S = sorted(set(S))
        if len(S) < p: continue
        L = loads(S, p)
        if L.min() < 1: continue
        g = prim_root(p)
        r = energies(S, p, g)
        def fmt(r):
            out = []
            for k in ('sqrt', 'quarter', 'full'):
                E, mm = r[k][0], r[k][1]
                out.append('%.3f(%d) %.2f' % (E, mm, len(S) * (1 - E) / p))
            return ' ; '.join(out)
        rt = [energies(random_proj(S, p, rng), p, g) for _ in range(2)]
        rs = energies([norm((rng.randrange(p), rng.randrange(p), 1), p) for _ in range(len(S))], p, g)
        print('%s %d %d %d %d | %s | %s | %.3f' % (f.split('/')[-1], p, L.max(), len(S), r['stab'], fmt(r),
              ' / '.join('%.3f,%.3f,%.3f' % (x['sqrt'][0], x['quarter'][0], x['full'][0]) for x in rt), rs['sqrt'][0]),
              flush=True)

main()
