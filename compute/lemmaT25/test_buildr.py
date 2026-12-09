#!/usr/bin/env python3
"""Soundness / non-vacuity test of cnfr.buildr (lean) on real cap-4 sets (Klein q = 11, the PG(2,7) sets).
Random frame: line l, V in l cap S, random collineation onto the CNF frame. Parameters read off the real set: na = |S\\l|,
spec = exact line counts at up to 3 random slopes not in S, nq = #(other slope points in S). The real set (fixed by
units) must satisfy buildr(nqlo <= nq <= nqhi); with the range excluding nq, or one spec count changed, it must not.
usage: test_buildr.py setfile p [trials]"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cnfr import buildr
from pysat.solvers import Cadical153
fn, p = sys.argv[1], int(sys.argv[2]); trials = int(sys.argv[3]) if len(sys.argv) > 3 else 6
random.seed(2)
def nrm(v):
    v = [x % p for x in v]
    for x in v:
        if x: i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
S0 = {nrm(list(map(int, l.split()))) for l in open(fn) if l.strip() and not l.startswith('#')}
PTS = sorted({nrm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
dot = lambda a, b: sum(x * y for x, y in zip(a, b)) % p
det = lambda M: (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
def key(v):
    if v[2]: i = pow(v[2], p - 2, p); return ('A', v[0] * i % p, v[1] * i % p)
    if v[0]: return ('I', v[1] * pow(v[0], p - 2, p) % p)
    return ('V',)
def solve(cnf, units):
    s = Cadical153(bootstrap_with=cnf.cl)
    r = s.solve(assumptions=units); s.delete(); return r
ok = 0
for tr in range(trials):
    while True:   # random collineation M (rows = new coordinates as linear forms); new l = {z = 0}, V = (0,1,0) in S
        M = [list(random.choice(PTS)) for _ in range(3)]
        if not det(M): continue
        S = {key(nrm([dot(r, P) for r in M])) for P in S0}
        if ('V',) in S: break
    sl = [m for m in range(p) if ('I', m) not in S]
    cnt = {m: [sum(1 for k in S if k[0] == 'A' and (m * k[1] + c - k[2]) % p == 0) for c in range(p)] for m in sl}
    T = random.sample(sl, min(3, len(sl)))
    qset = [m for m in range(p) if m not in T]
    nq = sum(1 for m in qset if ('I', m) in S); na = sum(1 for k in S if k[0] == 'A')
    spec = {m: cnt[m] for m in T}
    def units(lit, qv):
        u = [lit[('A', a, b)] if ('A', a, b) in S else -lit[('A', a, b)] for a in range(p) for b in range(p)]
        return u + [qv[m] if ('I', m) in S else -qv[m] for m in qset]
    cnf, qv, lit = buildr(p, na, spec, qset, max(0, nq - 1), nq + 1, lean=True)
    assert solve(cnf, units(lit, qv)), 'real set rejected'
    for lo, hi in ((nq + 1, nq + 2), (max(0, nq - 2), nq - 1)):
        if hi < 0 or lo > len(qset): continue
        cnf2, qv2, lit2 = buildr(p, na, spec, qset, lo, hi, lean=True)
        assert not solve(cnf2, units(lit2, qv2)), 'wrong nq range accepted'
    m = T[0]; bad = list(cnt[m]); c = random.randrange(p); bad[c] = (bad[c] + 1) % 5
    cnf3, qv3, lit3 = buildr(p, na, {**spec, m: bad}, qset, max(0, nq - 1), nq + 1, lean=True)
    assert not solve(cnf3, units(lit3, qv3)), 'wrong spec accepted'
    ok += 1
print(f'{fn} p={p}: {ok}/{trials} frames OK (real set SAT; shifted nq range and a changed X-ray UNSAT)')
