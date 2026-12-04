"""Test of the moment chains of gen6.py: random affine x (22 points) and 3 centers among them, as units; the chain
targets set to the moments sum_P (x_P - 3 c_P) a^i b^j computed in Python: SAT; one target changed: UNSAT.
Plus the identity behind the clauses: for a set A and centers Q_i with P_k(m) = 3 sum (y_i - m x_i)^k (k <= 5, all m)
the moments agree -- checked in the converse direction: moments(A) - 3 moments(Q) = 0 implies the P_k identity."""
import random, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen6 import moments, CNF, p
CAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tb', 'cadical')
def solve(cnf):
    txt = f'p cnf {cnf.n} {len(cnf.cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)
    return subprocess.run([CAD, '-q'], input=txt, capture_output=True, text=True).returncode
rnd = random.Random(2); aff = [(a, b) for a in range(p) for b in range(p)]
for t in range(5):
    A = set(rnd.sample(aff, 22)); C = set(rnd.sample(sorted(A), 3))
    tg = {(i, j): sum((1 - 3*(P in C)) * pow(P[0], i, p) * pow(P[1], j, p) for P in A) % p
          for i in range(6) for j in range(6 - i) if i + j}
    def mk(tgt):
        cnf = CNF(0); xl = {P: cnf.new() for P in aff}; cl = {P: cnf.new() for P in aff}
        for P in aff:
            cnf.add([xl[P]] if P in A else [-xl[P]]); cnf.add([cl[P]] if P in C else [-cl[P]])
        moments(cnf, xl, cl, aff, tgt); return cnf
    assert solve(mk(tg)) == 10
    k = rnd.choice(sorted(tg)); bad = dict(tg); bad[k] = (bad[k] + 1 + rnd.randrange(12)) % p
    assert solve(mk(bad)) == 20
# P_k identity <-> moments: P_k(m) - 3 sum_i (y_i - m x_i)^k = sum_j C(k,j)(-m)^j M_{j,k-j}, M = weighted moments
from math import comb
for t in range(200):
    A = set(rnd.sample(aff, 22)); C = set(rnd.sample(sorted(A), 3))
    M = lambda i, j: sum((1 - 3*(P in C)) * pow(P[0], i, p) * pow(P[1], j, p) for P in A) % p
    for k in range(1, 6):
        for m in range(p):
            lhs = (sum(pow(b - m*a, k, p) for a, b in A) - 3*sum(pow(b - m*a, k, p) for a, b in C)) % p
            assert lhs == sum(comb(k, j) * pow(-m, j, p) * M(j, k - j) for j in range(k + 1)) % p
print('test_gen6 OK: 5 random (A, centers): chains SAT at the true moments, UNSAT with one moment changed; '
      'P_k / moment identity on 200 random sets')
