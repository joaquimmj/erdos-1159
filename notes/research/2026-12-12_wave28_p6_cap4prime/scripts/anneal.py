"""Simulated annealing for (1..4)-sets of fixed size s in PG(2,q) (swap moves).
Cost = #empty lines + sum over lines of max(0, load-4).  Appends hits to ../sets/q{q}.txt.
Usage: python3 anneal.py q smin smax tries iters"""
import sys, random, math
from plane import pg2

def run(q, s, iters, rnd):
    pts, lines, ptlines = pg2(q)
    N = len(pts)
    S = set(rnd.sample(range(N), s))
    load = [sum(1 for i in L if i in S) for L in lines]
    def c(x): return (1 if x == 0 else 0) + max(0, x-4)
    cost = sum(c(x) for x in load)
    T = 1.0
    Sl = list(S); out = [i for i in range(N) if i not in S]
    for it in range(iters):
        if cost == 0: return sorted(Sl)
        a = rnd.randrange(s); b = rnd.randrange(N-s)
        P, Q = Sl[a], out[b]
        d = 0
        common = set(ptlines[P]) & set(ptlines[Q])
        for j in ptlines[P]:
            if j in common: continue
            d += c(load[j]-1) - c(load[j])
        for j in ptlines[Q]:
            if j in common: continue
            d += c(load[j]+1) - c(load[j])
        if d <= 0 or rnd.random() < math.exp(-d/T):
            for j in ptlines[P]: load[j] -= 1
            for j in ptlines[Q]: load[j] += 1
            Sl[a], out[b] = Q, P
            cost += d
        T = max(0.08, T*0.99999)
    return None

if __name__ == '__main__':
    q, smin, smax, tries, iters = map(int, sys.argv[1:6])
    rnd = random.Random(12345)
    with open(f'../sets/q{q}.txt', 'a') as f:
        for s in range(smin, smax+1):
            hits = 0
            for k in range(tries):
                r = run(q, s, iters, rnd)
                if r:
                    hits += 1
                    f.write("A %d %s\n" % (s, " ".join(map(str, r)))); f.flush()
            print(q, s, "hits", hits, "/", tries, flush=True)
