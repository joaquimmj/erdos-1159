"""Test of the affine form of Lemma Delta (NOTE.md, Lemma D-aff) on random sets found by local search:
A in AG(2,p), M a set of slopes, every line with slope in M meets A in 1..4 points, |A| = p+e, 0 <= e <= p-2,
|A| < 2|M|+1.  Claim: Disc_X G != 0 and sum_{m in M} sum_c (n_m(c)-2)_+ <= e(e-1).
usage: python3 test_affine.py p nM trials seed"""
import sys, random
from geom import *

def search(p, Mset, size, rng, steps=20000):
    pts = [(a, b) for a in range(p) for b in range(p)]
    A = set(rng.sample(pts, size))
    def cnt(A):
        return {(m, c): 0 for m in Mset for c in range(p)}
    def cost(A):
        n = cnt(A)
        for a, b in A:
            for m in Mset: n[(m, (b - m*a) % p)] += 1
        return sum(max(0, 1 - x) + max(0, x - 4) for x in n.values())
    c = cost(A)
    for _ in range(steps):
        if c == 0: return A
        out = rng.choice(list(A)); inn = rng.choice([q for q in pts if q not in A])
        B = (A - {out}) | {inn}; cb = cost(B)
        if cb <= c or rng.random() < 0.05: A, c = B, cb
    return None

def main(p, nM, trials, seed):
    rng = random.Random(seed); found = 0
    for _ in range(trials):
        Mset = sorted(rng.sample(range(p), nM))
        size = rng.randint(p, min(2*p - 2, 2*nM))
        A = search(p, Mset, size, rng)
        if A is None: continue
        e = len(A) - p
        R = [[1]]
        for a_, b_ in A:
            lin = trim([(-b_) % p, a_ % p]); new = [[] for _ in range(len(R) + 1)]
            for i, c in enumerate(R):
                new[i + 1] = padd(new[i + 1], c, p); new[i] = padd(new[i], pmul(c, lin, p), p)
            R = new
        G = R[p:p + e + 1]
        D = resultant(G, [pmul([i], G[i], p) for i in range(1, e + 1)], p) if e >= 2 else [1]
        lhs = sum(max(sum(1 for a, b in A if (b - m*a) % p == c) - 2, 0) for m in Mset for c in range(p))
        assert D, ('Disc == 0', sorted(A), Mset)
        assert lhs <= e*(e - 1), (lhs, e)
        found += 1
        print(f'  |A|={len(A)} e={e} |M|={nM}: lhs={lhs} <= e(e-1)={e*(e-1)}, deg Disc={len(D)-1}', flush=True)
    print(f'p={p} |M|={nM}: {found} sets tested, all pass')

if __name__ == '__main__':
    main(*map(int, sys.argv[1:5]))
