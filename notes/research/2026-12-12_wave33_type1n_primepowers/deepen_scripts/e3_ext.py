"""E3 extension at q = 32: S = graph(f) ∪ graph(g) ∪ I, f F_2-linear, g ARBITRARY, I ⊆ line at infinity.
Is there such an S, blocking with cap 5?

Reduction: shear (x,y)->(x,y+ex) removes the x term, so f = sum_{i=1..4} a_i x^(2^i); orbits under
x->ax, y->dy, Frobenius.  For each orbit representative with all weights <= 2 (otherwise a line carries
>= 8 points of graph(f)), a CaDiCaL run decides the existence of g and I.
usage: python3 e3_ext.py [per-instance timeout s]
"""
import sys, time, signal
import numpy as np
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from pg2 import GF2r

r = 5; F = GF2r(r); q = F.q; mul = F.mul; M = F.M
T = int(sys.argv[1]) if len(sys.argv) > 1 else 60
g = F.exp[1]
def enc(a): return a[0] | a[1] << 5 | a[2] << 10 | a[3] << 15
def dec(v): return [(v >> (5 * k)) & 31 for k in range(4)]
pw = [1 << i for i in range(1, 5)]
seen = np.zeros(1 << 20, dtype=bool)
reps = []
for v in range(1, 1 << 20):
    if seen[v]: continue
    reps.append(v)
    stack = [v]; seen[v] = True
    while stack:
        a = dec(stack.pop())
        for b in ([mul(F.pw(g, pw[i]), a[i]) for i in range(4)], [mul(g, x) for x in a], [mul(x, x) for x in a]):
            w = enc(b)
            if not seen[w]:
                seen[w] = True; stack.append(w)
print("orbits of nonzero f (mod shear):", len(reps), flush=True)
xs = np.arange(q)
def table(a):
    f = np.zeros(q, dtype=np.int64)
    for i in range(4):
        f ^= M[a[i]][M[xs, xs] if i == 0 else f_pow[i]]
    return f
sq = M[xs, xs]; f_pow = [sq]
for i in range(3): f_pow.append(M[f_pow[-1], f_pow[-1]])
def table(a):
    f = np.zeros(q, dtype=np.int64)
    for i in range(4): f ^= M[a[i]][f_pow[i]]
    return f
good = []
for v in reps:
    f = table(dec(v))
    maxw = 0
    for m in range(q):
        h = f ^ M[m][xs]
        k = int(np.sum(h == 0)).bit_length() - 1
        maxw = max(maxw, k)
    if maxw <= 2: good.append((v, f))
print("orbit reps with all weights <= 2:", len(good), flush=True)
res = {"SAT": 0, "UNSAT": 0, "TIMEOUT": 0}
for v, f in good:
    pool = IDPool()
    z = lambda x, y: pool.id(("z", x, y))
    I = lambda m: pool.id(("I", m))        # m = q means vertical point
    cl = []
    for x in range(q):
        lits = [z(x, y) for y in range(q)]
        cl.append(lits); cl += CardEnc.atmost(lits, 1, vpool=pool, encoding=EncType.seqcounter).clauses
    linf = [I(m) for m in range(q + 1)]
    cl.append(linf); cl += CardEnc.atmost(linf, 5, vpool=pool, encoding=EncType.seqcounter).clauses
    for m in range(q):
        for b in range(q):
            ys = M[m][xs] ^ b
            nf = int(np.sum(f == ys))
            lits = [z(x, int(ys[x])) for x in range(q) if f[x] != ys[x]] + [I(m)]
            if nf == 0: cl.append(lits)
            if nf + len(lits) > 5:
                cl += CardEnc.atmost(lits, 5 - nf, vpool=pool, encoding=EncType.seqcounter).clauses
    s = Solver(name="cadical153", bootstrap_with=cl)
    t0 = time.time()
    def stop(*a): s.interrupt()
    import threading
    tm = threading.Timer(T, stop); tm.start()
    out = s.solve_limited(expect_interrupt=True)
    tm.cancel()
    key = "SAT" if out else ("UNSAT" if out is False else "TIMEOUT")
    res[key] += 1
    print("rep", dec(v), key, "%.1fs" % (time.time() - t0), flush=True)
    if out:
        mdl = set(l for l in s.get_model() if l > 0)
        gg = [next(y for y in range(q) if z(x, y) in mdl) for x in range(q)]
        Iset = [m for m in range(q + 1) if I(m) in mdl]
        print("SAT f=", dec(v), "g=", gg, "I=", Iset, flush=True)
    s.delete()
print("results:", res)
