"""Add exact quadratic pair identities to the flag model and solve with CP-SAT.
Q1: ordered pairs of distinct S-points with profiles (a,a'): x_a x_a' - [a=a'] x_a = sum_{i,M} w_{i,M} m_M(a)(m_M(a') - [a=a'])
Q2: pairs (X off with profile b, Y in S with profile a): z_b x_a = sum_{i,M} u_{i,M,b} m_M(a)
"""
import sys, time, json
from collections import defaultdict
from ortools.sat.python import cp_model
from flag import Flag, tvec, TYPES

def solve_quad(F, tl=300, workers=2, q1=True, q2=True, hint=None):
    m = cp_model.CpModel()
    big = F.N * (F.q + 1)
    V = {}
    for k, v in enumerate(F.vars):
        ub = F.ub[k] if F.ub[k] is not None else big
        V[v] = m.NewIntVar(0, int(ub), str(k))
    for row, rhs, tag in F.eqs:
        m.Add(sum(c * V[v] for v, c in row.items()) == rhs)
    prods = {}
    def prod(u, v):
        key = (u, v)
        if key not in prods:
            hi = F.s * F.N
            p = m.NewIntVar(0, hi, 'p%d' % len(prods))
            m.AddMultiplicationEquality(p, [V[u], V[v]])
            prods[key] = p
        return prods[key]
    if q1:
        Pin = F.Pin
        for ia, a in enumerate(Pin):
            for a2 in Pin[ia:]:
                row = []
                for (i, M), wv in F.W.items():
                    if i < 2: continue
                    ma, mb = M.count(a), M.count(a2)
                    c = ma * (mb - (1 if a == a2 else 0))
                    if c: row.append(c * V[wv])
                lhs = sum(row) if row else 0
                p = prod(F.X[a], F.X[a2])
                if a == a2:
                    m.Add(lhs == p - V[F.X[a]])
                else:
                    m.Add(lhs == p)
    if q2:
        byb = defaultdict(list)
        for (i, M, b), uv in F.U.items():
            byb[b].append((M, uv))
        for b in F.Pout:
            for a in F.Pin:
                row = [M.count(a) * V[uv] for M, uv in byb[b] if M.count(a)]
                m.Add((sum(row) if row else 0) == prod(F.Z[b], F.X[a]))
    if hint:
        for v, val in hint.items():
            if v in V: m.AddHint(V[v], val)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = tl
    sol.parameters.num_workers = workers
    st = sol.Solve(m)
    name = sol.StatusName(st)
    out = None
    if name in ('OPTIMAL', 'FEASIBLE'):
        out = {v: sol.Value(V[v]) for v in F.vars if sol.Value(V[v])}
    return name, out

if __name__ == '__main__':
    q, s, t3 = map(int, sys.argv[1:4]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 300
    t = tvec(q, s, t3)
    F = Flag(q, s, t)
    t0 = time.time()
    st, sol = solve_quad(F, tl)
    print(q, s, t3, t, F.size(), st, round(time.time() - t0, 1), flush=True)
    if sol:
        json.dump({str(k): v for k, v in sol.items()}, open(f"qwit_q{q}_s{s}_t{t3}.json", "w"))
        for k, v in sorted(sol.items(), key=str):
            if k[0] in 'xzw': print(k, v)
