"""Arithmetic feasibility of sets of type (1,n) in a projective plane of order q.
Standard equations (every line meets S in 1 or n points, 2 <= n <= q):
   t1 + tn = q^2+q+1,  t1 + n tn = s(q+1),  n(n-1) tn = s(s-1)
=> s^2 - s(1 + n(q+1)) + n(q^2+q+1) = 0, and (n-1) | (s-1), (n-1) | (s-q-1).
We list, for q = p^r (p <= 47, r <= 14) and every n with (n-1) | q, the integer solutions s."""
from math import isqrt


def primes(N):
    return [p for p in range(2, N + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def sols(q, n):
    B = 1 + n * (q + 1)
    D = B * B - 4 * n * (q * q + q + 1)
    if D < 0:
        return []
    s0 = isqrt(D)
    if s0 * s0 != D:
        return []
    out = []
    for s in {(B - s0) // 2, (B + s0) // 2}:
        if (B - s0) % 2 == 0 and (s - 1) % (n - 1) == 0 and (s - q - 1) % (n - 1) == 0 and 0 < s:
            tn = s * (s - 1) // (n * (n - 1))
            if tn * n * (n - 1) == s * (s - 1):
                out.append(s)
    return sorted(out)


if __name__ == "__main__":
    found = []
    for p in primes(47):
        for r in range(1, 15):
            q = p ** r
            for e in range(0, r + 1):
                n = p ** e + 1
                if n > q:
                    continue
                for s in sols(q, n):
                    found.append((p, r, e, n, s))
    for f in found:
        p, r, e, n, s = f
        q = p ** r
        kind = ""
        if 2 * e == r and s == q + p ** e + 1:
            kind = "Baer subplane size"
        elif 2 * e == r and s == p ** (3 * e) + 1:
            kind = "unital size"
        elif e == r:
            kind = "n = q+1 (a line) " if s == q + 1 else "n=q+1"
        print(f"p={p:2d} r={r:2d} q={q:>12d} n=p^{e}+1={n:>8d} s={s:>14d} {kind}")
    print("total parameter sets:", len(found))
    extra = [f for f in found if not (2 * f[2] == f[1] or f[2] == f[1])]
    print("parameter sets other than e = r/2 or e = r:", extra)
