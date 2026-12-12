"""Checks for memo sections 2-3 (W28-p2-pplus1).
(a) r | p+1: A mod r has rank N-1, kernel <1>, image {sum = 0}; A^T A = J - I mod r.
(b) injectivity: T is recovered from its loads mod r (r >= 3, r | p+1); mod 2 up to complement.
(c) complement symmetry of 'no load = 0 mod r'.
(d) Lemma M3: p = 2 mod 3 => every T has a line with load = 0 mod 3 (random sets + witnesses).
(e) witnesses: residues of loads mod each r | p+1.
"""
import sys, random, numpy as np
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import plane, rank_mod, read_set
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'results', '')
random.seed(1)
WIT = {7: 'q7_cap4.txt', 11: 'q11_cap4.txt', 13: 'q13_cap5.txt', 17: 'q17_cap5.txt', 19: 'q19_cap5.txt'}

def divisors(n):
    return [d for d in range(2, n + 1) if n % d == 0]

def isprime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))

for p in [5, 7, 11, 13, 17, 19]:
    pts, A = plane(p)
    N = len(pts)
    one = np.ones(N, dtype=np.int64)
    for r in divisors(p + 1):
        ok_ata = np.array_equal((A.T @ A) % r, (np.ones((N, N), dtype=np.int64) - np.eye(N, dtype=np.int64)) % r)
        ok_ker1 = not ((A @ one) % r).any()
        rk = rank_mod(A, r) if (isprime(r) and N <= 400) else None
        # (b) injectivity on random sets
        bad = 0
        for trial in range(200):
            T = np.array([random.random() < random.choice([0.02, 0.1, 0.5]) for _ in range(N)], dtype=np.int64)
            y = (A @ T) % r
            z = (A.T @ y) % r                     # = (s - m) mod r
            vals = sorted(set(z.tolist()))
            if r == 2:
                rec_ok = len(vals) <= 2
            else:
                # m = t - z must be 0/1 for exactly one t
                cands = [t for t in range(r) if set(((t - z) % r).tolist()) <= {0, 1}]
                rec = [((t - z) % r) for t in cands]
                if T.sum() in (0, N):   # constant T: T and its complement both fit (expected)
                    rec_ok = any(np.array_equal(x, T) for x in rec)
                else:
                    rec_ok = len(cands) == 1 and np.array_equal(rec[0], T)
            bad += (not rec_ok)
            # (c) complement
            yc = (A @ (1 - T)) % r
            assert np.array_equal((y == 0), (yc == 0))
        print(f"p={p} r={r}: A^TA=J-I mod r {ok_ata}; A1=0 mod r {ok_ker1}; rank_r(A)={rk} (N-1={N-1}); "
              f"recovery failures {bad}/200")
    # (d) mod-3 lemma
    if p % 3 == 2:
        worst = 0
        for trial in range(2000):
            T = np.array([random.random() < random.random() for _ in range(N)], dtype=np.int64)
            y = A @ T
            nz = int(((y % 3) == 0).sum())
            assert nz >= 1
        print(f"p={p}: mod-3 lemma holds on 2000 random sets")
    if p in WIT:
        S = read_set(R + WIT[p], p, pts)
        T = np.zeros(N, dtype=np.int64); T[S] = 1
        y = A @ T
        print(f"p={p} witness {WIT[p]} |S|={len(S)} loads {sorted(set(y.tolist()))}; "
              + "; ".join(f"#loads=0 mod {r}: {int(((y % r) == 0).sum())}" for r in divisors(p + 1)))
