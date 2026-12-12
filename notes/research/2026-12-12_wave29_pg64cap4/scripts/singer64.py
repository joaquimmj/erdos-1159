"""PG(2,64) as GF(2^18)*/GF(64)*: points and lines indexed by Z_4161.

Point i  <-> omega^i (mod GF(64)*).
Line  j  <-> {i : Tr_{2^18/2^6}(omega^(i-j)) = 0}  = D + j.
Frobenius x -> x^2 acts as i -> 2i and maps D to D (Tr(x^2) = Tr(x)^2).
"""
import json, os, sys

N = 4161
Q = 64
POLY = (1 << 18) | (1 << 7) | 1        # x^18 + x^7 + 1
ORD = (1 << 18) - 1                    # 262143 = 3^3 * 7 * 19 * 73


def tables():
    exp = [0] * (2 * ORD)
    log = [0] * (1 << 18)
    x = 1
    for i in range(ORD):
        exp[i] = x
        log[x] = i
        x <<= 1
        if x >> 18:
            x ^= POLY
    assert x == 1
    for i in range(ORD, 2 * ORD):
        exp[i] = exp[i - ORD]
    return exp, log


EXP, LOG = tables()
# primitivity of x: x^(ORD/p) != 1 for each prime p | ORD
for p in (3, 7, 19, 73):
    assert EXP[ORD // p] != 1, p


def pw(i, e):
    """omega^i raised to e, returned as a log."""
    return (i * e) % ORD


def trace_is_zero(i):
    # Tr(x) = x + x^64 + x^4096 for x = omega^i
    a = EXP[i % ORD]
    b = EXP[(i * 64) % ORD]
    c = EXP[(i * 4096) % ORD]
    return (a ^ b ^ c) == 0


def difference_set():
    D = [i for i in range(N) if trace_is_zero(i)]
    assert len(D) == Q + 1
    # Singer property: every nonzero difference exactly once
    cnt = [0] * N
    for a in D:
        for b in D:
            if a != b:
                cnt[(a - b) % N] += 1
    assert all(c == 1 for c in cnt[1:]), "not a planar difference set"
    assert sorted((2 * d) % N for d in D) == sorted(D)
    return D


D = difference_set()

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "singer64_D.json")
    with open(out, "w") as f:
        json.dump({"N": N, "poly": "x^18+x^7+1", "D": D}, f)
    print("D ok, |D| =", len(D), "first:", D[:10])
