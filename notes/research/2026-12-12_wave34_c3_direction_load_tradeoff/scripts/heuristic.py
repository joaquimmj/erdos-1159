"""First-moment heuristic for DLT (heuristic, not a proof).  Model: f a uniform permutation (slope 0 bijective);
the other slopes independent; a slope is bijective with prob p!/p^p, and a non-bijective slope class has all loads
<= C with prob P(Pois(1) <= C)^p.  log E(p,C,k) = log p! + (k-1) log(p!/p^p) + (p-k) p log P(Pois(1)<=C).
k*(p,C) = largest k with log E >= 0 (0 if even k = 1 fails: no 'random-like' function with cap <= C)."""
from math import lgamma, log, exp, factorial
def P(C): return sum(exp(-1) / factorial(j) for j in range(C + 1))
def logE(p, C, k): return lgamma(p + 1) + (k - 1) * (lgamma(p + 1) - p * log(p)) + (p - k) * p * log(P(C))
def kstar(p, C):
    k = 0
    while k + 1 <= p and logE(p, C, k + 1) >= 0: k += 1
    return k
if __name__ == '__main__':
    ps = [11, 13, 17, 19, 23, 31, 41, 53, 61, 71, 83, 101, 151, 211, 307, 401, 601, 1009, 2003]
    print("p    " + "".join(f" C={C:<3}" for C in range(3, 9)))
    for p in ps:
        print(f"{p:<5}" + "".join(f" {kstar(p, C):<5}" for C in range(3, 9)))
    for C in range(3, 9):
        # largest p where k* >= 1 (random-like cap-C permutations predicted to exist)
        last = max(p for p in range(5, 200000, 2) if all(p % d for d in range(3, int(p**.5) + 1, 2)) and logE(p, C, 1) >= 0) if C < 7 else None
        print(f"C={C}: predicted end of the random regime (largest prime with log E(p,C,1) >= 0) = {last}")
