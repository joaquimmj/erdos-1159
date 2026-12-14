"""Check Lemma 1: a blocking set S of PG(2,p) (every line meets S) has
T3 = sum_L C(k_L,3) >= sum_L C(k_L-1,2) = (s^2-(2p+3)s+2(p^2+p+1))/2 >= (p^2-p-1/4)/2.
Usage: python3 -I triples_check.py p file [file ...]"""
import sys
from math import comb

def lines(p):
    pts = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
    return pts  # dual coordinates of lines

def load(path):
    S = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'):
            continue
        S.append(tuple(int(t) for t in ln.split()[:3]))
    return S

def main():
    p = int(sys.argv[1])
    L = lines(p)
    for f in sys.argv[2:]:
        S = load(f)
        s = len(S)
        ks = [sum(1 for (x, y, z) in S if (a * x + b * y + c * z) % p == 0) for (a, b, c) in L]
        assert sum(ks) == s * (p + 1)
        T3 = sum(comb(k, 3) for k in ks)
        lhs = sum(comb(k - 1, 2) for k in ks) if min(ks) >= 1 else None
        formula = (s * s - (2 * p + 3) * s + 2 * (p * p + p + 1)) // 2
        print(f"{f}: p={p} s={s} min_k={min(ks)} max_k={max(ks)} T3={T3} "
              f"sumC(k-1,2)={lhs} formula={formula} floor_bound={(p*p-p)/2:.1f} "
              f"ok={lhs is not None and lhs == formula and T3 >= lhs}")

main()
