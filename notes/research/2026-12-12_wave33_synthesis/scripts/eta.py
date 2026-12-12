# Skew-line fractions for unions of monomial cubic graphs  y = c_i x^3  (plus the point (0:1:0)),
# at primes p and at q = 27.  Chebotarev/Entin (AGY Thm 3.1/3.2) predicts, for p > 3 and generic c_i,
# a skew fraction  prod_i (#derangements of S_3 / 6) = 3^-k  among the lines y = mx + b.
# (1) the char-3 two-graph construction c = (1, nu), nu a non-square: skew fraction at primes vs q = 27;
# (2) k = 4 cubic graphs (the K_3 "kr:3" shape): skew fraction for random c's and its minimum over
#     random choices, at p = 233 (where kr:3 cap-8 blocking sets exist) and larger p.
import sys, numpy as np
from pg import GF

def loads_cubics(q, cs):
    F = GF(q); add, mul, neg = F.add, F.mul, F.neg
    x = np.arange(q); x3 = mul[mul[x, x], x]
    L = np.zeros((q, q), np.int32)              # L[m, b] = load of line y = m x + b
    for c in cs:
        cx3 = mul[c, x3]
        for m in range(q):
            b = add[cx3, neg[mul[m, x]]]
            np.add.at(L[m], b, 1)
    return L

def report(q, cs, label):
    L = loads_cubics(q, cs)
    skew = (L == 0).mean(); h = np.bincount(L.ravel())
    print(f"{label:34s} q={q:5d} k={len(cs)}  skew={skew:.4f} (3^-k={3.0**-len(cs):.4f})  maxload={L.max()}  hist={h.tolist()}", flush=True)
    return skew, L.max()

def nonsquare(q):
    F = GF(q); sq = set(int(F.mul[a, a]) for a in range(1, q))
    return next(a for a in range(2, q) if a not in sq)

if __name__ == '__main__':
    print("# (1) two-graph construction {y = x^3} u {y = nu x^3} u {(0:1:0)}")
    for q in (27, 29, 101, 233, 1009):
        report(q, [1, nonsquare(q)], "two-graph c=(1,nu)")
    print("# (2) k = 4 cubic graphs with random c (kr:3 shape); min skew over random choices")
    rng = np.random.default_rng(3)
    for p, trials in ((233, 300), (1009, 60)):
        vals = []
        for t in range(trials):
            cs = list(rng.choice(np.arange(1, p), 4, replace=False))
            L = loads_cubics(p, cs); vals.append((L == 0).sum())
        vals = np.array(vals); N = p * p
        print(f"p={p:5d} trials={trials}: skew lines min={vals.min()} mean={vals.mean():.1f} "
              f"(N/81={N/81:.1f}); min fraction={vals.min()/N:.4f} mean fraction={vals.mean()/N:.4f}", flush=True)
