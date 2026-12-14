"""Census of one-orbit Singer sets (singer:d:1 and singer:d:0) that are 'almost blocking':
the orbit O misses a few line orbits (classes j mod m with load 0) and has max load K <= KMAX elsewhere.
Same model as wave 25b (scan.py): point i = x^i in GF(p^3)=F_p[x]/(x^3-cx^2-bx-a), D = {i : [x^2]x^i = 0},
line j = D + j, subgroup of order d = residues mod m (m = N/d), Frobenius i -> p i.
usage: census.py pmin pmax KMAX ZMAX out.jsonl
"""
import sys, os, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../compute/lsinv'))
import groups

LO, HI = 2.5, 6.0


def divisors(n):
    ds = [1]
    for q in groups.prime_factors(n):
        e = 0; t = n
        while t % q == 0: t //= q; e += 1
        ds = [x * q ** k for x in ds for k in range(e + 1)]
    return sorted(ds)


def getD(p):
    M, abc = groups.singer_matrix(p)
    out = subprocess.run([os.path.join(HERE, 'dset'), str(p), *map(str, abc)], capture_output=True, text=True,
                         check=True).stdout.split()
    return np.array(list(map(int, out[1:])), dtype=np.int64), abc


def run(p, KMAX, ZMAX):
    N = p * p + p + 1
    D, abc = getD(p)
    recs = []
    for d in divisors(N):
        m = N // d
        if m == 1 or d == 1: continue
        L = np.bincount(D % m, minlength=m).astype(np.int32)
        j = np.arange(m)
        # orbits of residues under t -> p t (f = 1) or single residues (f = 0)
        seen = np.zeros(m, bool)
        for t in range(m):
            if seen[t]: continue
            o = sorted({t, t * p % m, t * p * p % m})
            for u in o: seen[u] = True
            for f, T in ((1, o),):
                size = len(T) * d
                if not (LO * p <= size <= HI * p): continue
                load = np.zeros(m, np.int32)
                for u in T: load += L[(u - j) % m]
                z = int((load == 0).sum()); K = int(load.max())
                if 1 <= z <= ZMAX and K <= KMAX:
                    recs.append(dict(p=p, abc=abc, d=d, m=m, f=f, T=[int(x) for x in T], size=size, K=K, z=z,
                                     missed=[int(x) for x in np.nonzero(load == 0)[0]],
                                     hist={int(a): int(b) for a, b in zip(*np.unique(load, return_counts=True))}))
        # f = 0: one coset (all cosets are translates of each other, so u = 0 suffices)
        if LO * p <= d <= HI * p:
            load = L[(0 - j) % m]
            z = int((load == 0).sum()); K = int(load.max())
            if 1 <= z <= ZMAX and K <= KMAX:
                recs.append(dict(p=p, abc=abc, d=d, m=m, f=0, T=[0], size=d, K=K, z=z,
                                 missed=[int(x) for x in np.nonzero(load == 0)[0]],
                                 hist={int(a): int(b) for a, b in zip(*np.unique(load, return_counts=True))}))
    return recs


if __name__ == '__main__':
    a, b, KMAX, ZMAX = map(int, sys.argv[1:5])
    out = open(sys.argv[5], 'w')
    for p in range(a, b + 1):
        if not groups.isprime(p): continue
        for r in run(p, KMAX, ZMAX): out.write(json.dumps(r) + '\n')
        out.flush()
