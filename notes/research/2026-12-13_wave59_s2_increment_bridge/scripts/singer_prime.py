"""N5: primes p for which N = p^2+p+1 is prime (Singer part of the class K empty: Z_N has no proper
nontrivial subgroup), and primes for which every divisor d of N with 1 < d < N has min(d, N/d) < p^(1/2)."""
import math
def is_prime(n):
    if n < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % a == 0: return n == a
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def factor(n):
    f = []; d = 2
    while d * d <= n:
        while n % d == 0: f.append(d); n //= d
        d += 1 if d == 2 else 2
    if n > 1: f.append(n)
    return f
out = []
for X in (100, 1000, 10000, 100000):
    ps = [p for p in range(5, X) if is_prime(p)]
    prime_N = [p for p in ps if is_prime(p * p + p + 1)]
    out.append('p < %d: %d primes, %d with N = p^2+p+1 prime (%.3f); first: %s' % (
        X, len(ps), len(prime_N), len(prime_N) / len(ps), prime_N[:12]))
# balanced divisors: d | N with p^(1/2) <= d <= N / p^(1/2)
ps = [p for p in range(5, 3000) if is_prime(p)]
bal = 0
for p in ps:
    N = p * p + p + 1; fs = factor(N)
    divs = {1}
    for f in fs: divs |= {d * f for d in divs}
    if any(math.sqrt(p) <= d <= N / math.sqrt(p) for d in divs if d not in (1, N)): bal += 1
out.append('p < 3000: %d of %d primes have a Singer subgroup with order and index both >= sqrt(p)' % (bal, len(ps)))
print('\n'.join(out)); open('../out/singer_prime.txt', 'w').write('\n'.join(out) + '\n')
