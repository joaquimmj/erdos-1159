"""Plane-free verifier for prime p: python3 verify_prime.py p C witness_file.
Reads the 'c points x,y,z ...' line, recomputes every line load by direct arithmetic
mod p, the C = 6 moment window, and the pencil at V = (0:1:0)."""
import sys, math
p, C, f = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
pts = None
for l in open(f):
    if l.startswith('c points'):
        pts = [tuple(int(t) for t in w.split(',')) for w in l.split()[2:]]
S = set(pts)
def norm(v):
    for k in (2, 1, 0):
        if v[k] % p:
            iv = pow(v[k], p - 2, p)
            return tuple(c * iv % p for c in v)
lines = {norm((a, b, c)) for a in range(p) for b in range(p) for c in range(p) if (a, b, c) != (0, 0, 0)}
assert len(lines) == p * p + p + 1
loads = {L: sum(1 for P in S if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % p == 0) for L in lines}
s, N = len(S), p * p + p + 1
B = C * (p + 1) + 1
r = math.sqrt(B * B - 4 * C * N)
pen = sorted(loads[L] for L in lines if L[1] == 0)  # lines through (0:1:0): b = 0
print('p=%d s=%d loads in [%d,%d] window [%.1f,%.1f] V in S: %s pencil %s' % (
    p, s, min(loads.values()), max(loads.values()), (B - r) / 2, (B + r) / 2, (0, 1, 0) in S, pen))
