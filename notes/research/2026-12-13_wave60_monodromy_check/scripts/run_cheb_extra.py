"""Extra check: characteristic 3, (s,t) = (1,5) (3 does not divide s t (t-s)): does the joint law converge
to S_5 x S_5 at rate q^{-1/2}?  Compared with primes of similar size.  Also the fixed-point covariance."""
import random
from run_cheb import analyse, run, decode
rng = random.Random(5)
def fixcov(p, r, s, t, logs):
    W, Z, H = run(p, r, s, t, logs)
    tot = sx = sy = sxy = 0
    for code, c in H.items():
        x = decode(code, 2, t)
        if x[0][1] == 0 or x[1][1] == 0: continue
        tot += c; sx += x[0][0]*c; sy += x[1][0]*c; sxy += x[0][0]*x[1][0]*c
    return sxy/tot - (sx/tot)*(sy/tot)
for r in (5, 7, 8, 9):
    q = 3**r; n = q-1
    analyse(3, r, 1, 5, [0], f"(1,5) single r={r}")
    analyse(3, r, 1, 5, [0, n//2], f"(1,5) +-1 r={r}")
    L = rng.sample(range(n), 2)
    analyse(3, r, 1, 5, L, f"(1,5) random pair r={r}")
    print(f"   fixed-point covariance (+-1) r={r}: {fixcov(3, r, 1, 5, [0, n//2]):+.4f} (S_5 x S_5: 0)")
for p in (241, 2203, 6563, 19681):
    n = p-1
    analyse(p, 1, 1, 5, [0, n//2], f"prime (1,5) +-1")
    print(f"   fixed-point covariance p={p}: {fixcov(p, 1, 1, 5, [0, n//2]):+.4f}")
