"""Test of the H-root clauses of gen2s.py (--hroot). For random S = {V, P'} + 22 affine points (lines through the 14
directions of l_inf: 1 <= |l cap S| <= 4): (a) direct count in Python: every affine point lies on <= 3 or 14 H-root
lines (Lemma T, eta_Q a binary cubic form); (b) CNF with S as units + H-root clauses (HMAX = 3) is SAT; (c) negative
control: HMAX = 2 is UNSAT whenever some affine point lies on exactly 3 H-root lines."""
import random, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen2s import build, p, norm
from rho4f import iv
CAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tb', 'cadical')
def solve(cnf):
    txt = f'p cnf {cnf.n} {len(cnf.cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)
    return subprocess.run([CAD, '-q'], input=txt, capture_output=True, text=True).returncode
def pencils(A):
    pen = {'v': [0]*p}
    for a, b in A: pen['v'][(-a) % p] += 1
    for m in range(p):
        pen[m] = [0]*p
        for a, b in A: pen[m][(b - m*a) % p] += 1
    return pen
def over(A):
    return sum(max(0, x + (d in ('v', 0)) - 4)  for d, n in pencils(A).items() for x in n)
def Hroots(n):
    P = [sum(n[c]*pow(c, k, p) for c in range(p)) % p for k in range(4)]
    a1, a2, a3 = P[1]*iv(3) % p, P[2]*iv(3) % p, P[3]*iv(3) % p
    e1 = a1; e2 = (a1*a1 - a2)*iv(2) % p; e3 = (a1**3 - 3*a1*a2 + 2*a3)*iv(6) % p
    return {c for c in range(p) if (c**3 - e1*c*c + e2*c - e3) % p == 0}
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
allp = [(a, b) for a in range(p) for b in range(p)]
done = neg = 0; hist = {}
while done < int(sys.argv[2]) if len(sys.argv) > 2 else 8:
    A = rnd.sample(allp, 22)
    for it in range(3000):
        o = over(A)
        if o == 0: break
        i = rnd.randrange(22); q = rnd.choice([x for x in allp if x not in A]); B = A[:i] + [q] + A[i+1:]
        if over(B) <= o: A = B
    if over(A): continue
    pen = pencils(A); R = {d: Hroots(n) for d, n in pen.items()}
    cnt = [((-x0) % p in R['v']) + sum((y0 - m*x0) % p in R[m] for m in range(p)) for x0 in range(p) for y0 in range(p)]
    assert all(c <= 3 or c == 14 for c in cnt), cnt
    for c in cnt: hist[c] = hist.get(c, 0) + 1
    S = {norm((a, b, 1), p) for a, b in A} | {(0, 1, 0), (1, 0, 0)}
    assert solve(build(RHO=False, test=S, HROOT=True)) == 10
    if 3 in cnt: assert solve(build(RHO=False, test=S, HROOT=True, HMAX=2)) == 20; neg += 1
    done += 1
print(f'test_hroot OK: {done} random sets, H-root lines per affine point {dict(sorted(hist.items()))}, CNF SAT; '
      f'HMAX=2 rejected {neg}/{neg} sets with a 3-root point')
