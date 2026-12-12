# "Pencil-3-uniform" (1..C)-sets (shape A below; shape B is the char-3 two-graph shape): S contains a point O such that every line through O except one
# (the tangent T) has load exactly 3 (types v_1 = 1, v_3 = q at O).  Equivalently, in coordinates with
# O = (0:1:0) and T = (z = 0): S = {O} plus exactly two affine points on every vertical line, nothing else
# on z = 0; |S| = 2q + 1 (the centre of the C = 4 window).  This is the shape of the char-3 two-graph sets
# {(x,x^3)} u {(x,nu x^3)} u {O}.  SAT search (CaDiCaL via pysat, no proof logging): for given q and cap C,
# is there such a set?  Prints SAT (with a verified witness) / UNSAT / UNKNOWN (time limit).
import sys, time, numpy as np
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pg import PG

def run(q, C, tlimit, shape='A'):
    G = PG(q); N = G.N
    O = G.idx[(0, 1, 0)]
    T = [l for l in range(N) if tuple(G.P[l]) == (0, 0, 1)][0]     # line z = 0 (dual coords (0,0,1))
    pool = IDPool(); v = lambda i: pool.id(('x', i))
    cl = [[v(O)]]
    for i in G.Lpts[T]:
        if i != O:
            cl.append([-v(i)])
    for l in range(N):
        pts = [v(int(i)) for i in G.Lpts[l]]
        if l == T:
            continue
        if O in G.Lpts[l]:
            lits = [v(int(i)) for i in G.Lpts[l] if i != O]
            want = 1 if (shape == 'B' and G.idx[(0, 0, 1)] in G.Lpts[l]) else 2
            cl += CardEnc.equals(lits=lits, bound=want, vpool=pool, encoding=EncType.seqcounter).clauses
        else:
            cl.append(pts)
            cl += CardEnc.atmost(lits=pts, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
    # symmetry breaking (affine maps (x,y) -> (x+a, y+b), fixing O and T): put (0,0,1) in S.
    cl.append([v(G.idx[(0, 0, 1)])])
    s = Solver(name='cadical153', bootstrap_with=cl)
    t0 = time.time()
    import threading
    timer = threading.Timer(tlimit, lambda: s.interrupt()); timer.start()
    r = s.solve_limited(expect_interrupt=True); timer.cancel(); dt = time.time() - t0
    if r is True:
        m = set(x for x in s.get_model() if x > 0)
        S = [i for i in range(N) if v(i) in m]
        ld = G.loads(S)
        assert ld.min() >= 1 and ld.max() <= C and len(S) == 2 * q + (1 if shape == 'A' else 0)
        return 'SAT', dt, S
    return ('UNSAT' if r is False else 'UNKNOWN'), dt, None

if __name__ == '__main__':
    # usage: sat_pencil3.py q C shape tlimit   (shape A: exactly 2 affine points on every vertical line, |S| = 2q+1;
    #        shape B: exactly 1 on the vertical line x = 0 and 2 on the others, |S| = 2q, the two-graph shape)
    q, C, shape, tl = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4])
    res, dt, S = run(q, C, tl, shape)
    print(f"shape={shape} q={q:3d} C={C}  {res:7s}  {dt:7.1f}s" + (f"  witness={S}" if S and q <= 13 else ""), flush=True)
