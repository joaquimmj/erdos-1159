"""Encoding control at q = 9 (and q = 5): build an exact U2 set with W45's inst.py encoding (pysat CaDiCaL), then
(i) check it with mc.check for tiers d = 1..4 and centre sets k = 1, 3, 6 ('arc');
(ii) fix x to it in the CP-SAT model of mc_cp and confirm feasibility (tests the CP-SAT encoding itself)."""
import json
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "2026-12-13_wave45_q7_core_extraction", "scripts"))
from pysat.solvers import Cadical153
from plane import Plane
from mc import check
from run_k import centres_for
from mc_cp import build_cp
from ortools.sat.python import cp_model
import inst

for q in (5, 9):
    Pw, G = inst.build(q, "U2", sb=True)
    # direct CNF via pysat cardinality: reuse inst.to_cnf into a temp string
    import tempfile
    fn = tempfile.mktemp(suffix=".cnf")
    inst.to_cnf(Pw.N, G, fn)
    from pysat.formula import CNF
    cnf = CNF(from_file=fn)
    os.remove(fn)
    s = Cadical153(bootstrap_with=cnf.clauses)
    assert s.solve()
    m = s.get_model()
    S = [i for i in range(Pw.N) if m[i] > 0]
    P = Plane(q)
    x = [0] * P.N
    for i in S:
        x[i] = 1
    O = P.idx[(0, 1, 0)]
    for k in (1, 3, 6):
        C = [O] if k == 1 else centres_for(P, "arc", k)
        ex = set(j for c in C for j in P.through[c])
        far = [j for j in range(P.N) if j not in ex]
        chk = [check(P, x, C, "U2", d, ex, far)[0] for d in (1, 2, 3, 4)]
        cp = []
        for d in (1, 2, 3):
            mod, xv, _, _, _ = build_cp(q, C, "U2", d, P=P)
            for i in range(P.N):
                mod.Add(xv[i] == x[i])
            sol = cp_model.CpSolver()
            sol.parameters.num_workers = 1
            cp.append(sol.StatusName(sol.Solve(mod)))
        print(json.dumps({"q": q, "S": S, "k": k, "check_d1..4": chk, "cpsat_fixed_d1..3": cp}), flush=True)
