"""Explicit light-pencil (1..6)-set at p = 41 (found by symmetric SAT, symenc.py 41 6 20 3):
S = {(0:0:1), (1:0:0)} u {(x, 3x^3) : x != 0} u {(x, 10x^3), (x, 37x^3) : x a nonzero square}
      u {(x, 22x^3), (x, 29x^3) : x a non-square}.
Writes the witness file and runs the plane-free verifier."""
import subprocess, sys, os
p = 41
chi = lambda t: 1 if pow(t, (p - 1) // 2, p) == 1 else -1
S = {(0, 0, 1), (1, 0, 0)}
for x in range(1, p):
    S.add((x, 3 * x ** 3 % p, 1))
    for c in ((10, 37) if chi(x) == 1 else (22, 29)):
        S.add((x, c * x ** 3 % p, 1))
out = sys.argv[1] if len(sys.argv) > 1 else 'construct41.txt'
with open(out, 'w') as f:
    f.write('c points ' + ' '.join('%d,%d,%d' % P for P in sorted(S)) + '\n')
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, 'verify_prime.py'), str(p), '6', out])
