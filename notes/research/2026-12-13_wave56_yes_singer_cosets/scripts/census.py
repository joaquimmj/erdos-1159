#!/usr/bin/env python3
"""Census of unions of k cosets of Singer subgroups (general T, no Frobenius condition), exhaustive per (p, m, k).
usage: python3 census.py PMIN PMAX PART NPARTS OUT.jsonl
For every prime p in [PMIN, PMAX] (taken PART mod NPARTS in order), every divisor m of N = p^2+p+1 and every k = 1..4
with mean load mu = k(p+1)/m in [1.5, 8.5] (k = 4 only if m <= 1300, k = 3 only if m <= 6000), run ksearch (Ccap 12)
and store the min cap and the cumulative counts of good T containing 0."""
import sys, json, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))


def isprime(n):
    return n > 1 and all(n % r for r in range(2, int(n ** .5) + 1))


def divisors(n):
    ds = [1]; q = 2
    while q * q <= n:
        if n % q == 0:
            e = 0
            while n % q == 0: n //= q; e += 1
            ds = [d * q ** i for d in ds for i in range(e + 1)]
        q += 1
    if n > 1: ds = [d * i for d in ds for i in (1, n)]
    return sorted(ds)


if __name__ == "__main__":
  lo, hi, part, nparts, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
  primes = [p for p in range(max(lo, 5), hi + 1) if isprime(p)][part::nparts]
  with open(out, 'a') as f:
      for p in primes:
          N = p * p + p + 1
          for m in divisors(N):
              if m < 2: continue
              for k in (1, 2, 3, 4):
                  mu = k * (p + 1) / m
                  if not (1.5 <= mu <= 8.5) or k > m: continue
                  if k == 4 and m > 1300: continue
                  if k == 3 and m > 6000: continue
                  r = subprocess.run([os.path.join(HERE, 'ksearch'), str(p), str(m), str(k), '12', '0'],
                                     capture_output=True, text=True).stdout.split('\n')
                  hist = r[1].split()[1:]
                  w = r[2].split(); cum = [int(x) for x in w[3:15]]
                  best = None if w[16] == 'none' else int(w[16])
                  T = [int(x) for x in w[18:]] if best else None
                  f.write(json.dumps(dict(p=p, m=m, d=N // m, k=k, mu=round(mu, 3), Lhist=hist, cum=cum,
                                          best=best, T=T)) + '\n'); f.flush()
