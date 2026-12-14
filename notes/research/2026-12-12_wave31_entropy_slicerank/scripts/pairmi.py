"""Second-order line correlations (memo section 1.5): mutual information I(k_L ; k_L') in nats between
the loads of two distinct lines through a common point O, (O, L, L') uniform, split by O in S / O not in S.
Reference: the same statistic for the product of the marginal load law (0) and for random sets of equal size.
Reported as I * q (the natural scale, since the pencil constraint gives correlations of order 1/q)."""
import math, random
from collections import Counter
from sets import load, plane, NAMES

def mi(pairs):
    n = sum(pairs.values()); a = Counter(); b = Counter()
    for (x, y), c in pairs.items():
        a[x] += c; b[y] += c
    return sum(c / n * math.log(c * n / (a[x] * b[y])) for (x, y), c in pairs.items())

def stat(P, S):
    ld = P.loads(S); Sset = set(S); pin = Counter(); pout = Counter()
    for O in range(P.N):
        Ls = [ld[j] for j in P.pt_lines[O]]
        tgt = pin if O in Sset else pout
        for i in range(len(Ls)):
            for j in range(len(Ls)):
                if i != j:
                    tgt[(Ls[i], Ls[j])] += 1
    return mi(pin), mi(pout)

rng = random.Random(5)
for name in NAMES:
    q, S, lo, C = load(name); P = plane(q)
    a, b = stat(P, S)
    R = rng.sample(range(P.N), len(S)); ra, rb = stat(P, R)
    print(f'{name:12s} q={q:3d} s={len(S):4d}  q*I(O in S)={q*a:.3f}  q*I(O not in S)={q*b:.3f}   random: {q*ra:.3f} {q*rb:.3f}', flush=True)
