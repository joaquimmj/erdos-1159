"""Direction rigidity applied to U (dual): for a flag (m, R) with m a tangent line (m not in U) and R on m,
a dual transversal chooses for each X in m\\{R} one U-line L_X through X. A line M through R (M != m) is an
undetermined dual direction iff the q lines L_X meet M\\{R} in q distinct points. Lovasz-Schrijver (prime q):
non-linear (non-concurrent) transversal => at most (q-3)/2 undetermined. We maximise over non-linear
transversals with CP-SAT (1 worker) and report the optimum (or best bound) per flag."""
import sys, random, numpy as np, plane
from ortools.sat.python import cp_model

def nu_U(P, S, m, R, tlimit=20.0):
    q = P.q; inc = P.inc
    x = P.loads(S); Uset = set(np.nonzero(x >= 2)[0].tolist())
    Xs = [X for X in P.lines[m] if X != R]
    Ms = [M for M in P.ptlines[R] if M != m]
    mod = cp_model.CpModel(); c = {}
    for X in Xs:
        cand = [L for L in P.ptlines[X] if L in Uset]
        for L in cand: c[X, L] = mod.NewBoolVar('')
        mod.AddExactlyOne([c[X, L] for L in cand])
    und = {M: mod.NewBoolVar('') for M in Ms}
    # for each point Y not on m: chosen lines through Y
    through = {}
    for (X, L), v in c.items():
        for Y in P.lines[L]:
            if Y != X: through.setdefault(Y, []).append(v)
    for M in Ms:
        for Y in P.lines[M]:
            if Y == R: continue
            vs = through.get(Y, [])
            if vs: mod.Add(sum(vs) <= 1).OnlyEnforceIf(und[M])
    # forbid linear (concurrent) transversals
    nlin = 0
    for Z in range(P.N):
        if Z in P.lines[m]: continue
        ls = []
        for X in Xs:
            L = next(L for L in P.ptlines[Z] if inc[L, X])
            if (X, L) in c: ls.append(c[X, L])
            else: break
        else:
            mod.Add(sum(ls) <= q - 1); nlin += 1
    mod.Maximize(sum(und.values()))
    sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = tlimit
    st = sol.Solve(mod)
    return int(sol.ObjectiveValue()), int(sol.BestObjectiveBound()), sol.StatusName(st), nlin

def run(q, S, nflags, seed=0, tlimit=20.0):
    P = plane.PG2(q); rng = random.Random(seed)
    x = P.loads(S); tang = np.nonzero(x == 1)[0].tolist()
    out = []
    for _ in range(nflags):
        m = rng.choice(tang); R = rng.choice(list(P.lines[m]))
        out.append(nu_U(P, S, m, R, tlimit))
    return out
