"""C=5: extend the J3 scan to all primes < 419 (Weil bound, memo Lemma 3(c)) using bitmask covering.
A J3-invariant (1..5)-set needs 1<=|A|<=4 shifts covering F_p by translates of Q0=squares+{0}
and sum_a (1+chi(w-a)) <= 5 for every w."""
import itertools
def primes(a, b): return [x for x in range(a, b) if x > 1 and all(x % d for d in range(2, int(x ** .5) + 1))]
def scan(p, C=5):
    ch = [0] + [1 if pow(w, (p - 1) // 2, p) == 1 else -1 for w in range(1, p)]
    Q0 = sum(1 << w for w in range(p) if ch[w] >= 0)
    full = (1 << p) - 1
    def sh(a): return ((Q0 << a) | (Q0 >> (p - a))) & full   # bit w set iff w-a in Q0
    S = [sh(a) for a in range(p)]
    nonsq = next(x for x in range(2, p) if ch[x] == -1)
    hits = 0
    for k in range(1, C):
        cands = [(0,)] if k == 1 else [(0, b) + R for b in (1, nonsq)
                 for R in itertools.combinations([x for x in range(1, p) if x != b], k - 2)]
        for A in cands:
            m = 0
            for a in A: m |= S[a]
            if m != full: continue
            if all(sum(1 + ch[(w - a) % p] for a in A) <= C for w in range(p)):
                return A
    return None
res = {p: scan(p) for p in primes(7, 419)}
print("C=5 primes 7..418 with J3-invariant (1..5)-set:", [p for p, A in res.items() if A])
